"""
Test suite for orbit-driven video transitions in Layering Visual Vocabulary MCP Server.
Tests transition models, easing functions, per-frame computation, and AE export integration.
"""

import pytest
from layering_visual_vocabulary.server import (
    TransitionType,
    EasingFunction,
    BlendMode,
    StackPosition,
    TRANSITION_PATTERNS_CONFIG,
    _compute_easing,
    _sample_orbit_for_frame,
    compute_layer_transitions,
    get_transition_patterns,
    get_compositional_pattern,
    export_ae_project,
)


# ============================================================================
# EASING FUNCTIONS
# ============================================================================

class TestEasingFunctions:
    """Test _compute_easing helper"""

    def test_linear_identity(self):
        """Linear easing should return t unchanged"""
        for t in [0.0, 0.25, 0.5, 0.75, 1.0]:
            assert _compute_easing(t, EasingFunction.LINEAR) == t

    def test_ease_in_starts_slow(self):
        """Ease-in should be below linear at t=0.25"""
        assert _compute_easing(0.25, EasingFunction.EASE_IN) < 0.25

    def test_ease_out_ends_slow(self):
        """Ease-out should be above linear at t=0.25"""
        assert _compute_easing(0.25, EasingFunction.EASE_OUT) > 0.25

    def test_ease_in_out_symmetric(self):
        """Ease-in-out should be ~0.5 at t=0.5"""
        result = _compute_easing(0.5, EasingFunction.EASE_IN_OUT)
        assert abs(result - 0.5) < 0.01

    def test_bounds_clamped(self):
        """Easing should clamp to [0,1]"""
        assert _compute_easing(-0.5, EasingFunction.LINEAR) == 0.0
        assert _compute_easing(1.5, EasingFunction.LINEAR) == 1.0

    def test_endpoints(self):
        """All easing types should map 0->0 and 1->1"""
        for ease in EasingFunction:
            assert _compute_easing(0.0, ease) == 0.0
            assert abs(_compute_easing(1.0, ease) - 1.0) < 0.001

    def test_ease_in_monotonic(self):
        """Ease-in should be monotonically increasing"""
        values = [_compute_easing(t / 10.0, EasingFunction.EASE_IN) for t in range(11)]
        for i in range(len(values) - 1):
            assert values[i] <= values[i + 1]

    def test_ease_out_monotonic(self):
        """Ease-out should be monotonically increasing"""
        values = [_compute_easing(t / 10.0, EasingFunction.EASE_OUT) for t in range(11)]
        for i in range(len(values) - 1):
            assert values[i] <= values[i + 1]


# ============================================================================
# ORBIT SAMPLING
# ============================================================================

class TestSampleOrbitForFrame:
    """Test orbit trajectory sampling"""

    def test_empty_trajectory(self):
        """Empty trajectory returns empty dict"""
        assert _sample_orbit_for_frame([], 5, 10) == {}

    def test_single_frame_total(self):
        """total_frames <= 1 returns empty"""
        result = _sample_orbit_for_frame([{"x": 0.5}], 0, 1)
        assert result == {}

    def test_interpolation_midpoint(self):
        """Should interpolate to midpoint between two states"""
        traj = [{"x": 0.0}, {"x": 1.0}]
        result = _sample_orbit_for_frame(traj, 5, 11)
        assert abs(result["x"] - 0.5) < 0.01

    def test_endpoints(self):
        """First and last frames match trajectory endpoints"""
        traj = [{"val": 0.0}, {"val": 0.5}, {"val": 1.0}]
        first = _sample_orbit_for_frame(traj, 0, 10)
        last = _sample_orbit_for_frame(traj, 9, 10)
        assert abs(first["val"] - 0.0) < 0.01
        assert abs(last["val"] - 1.0) < 0.01

    def test_non_numeric_nearest(self):
        """Non-numeric values should take nearest state"""
        traj = [{"label": "start"}, {"label": "end"}]
        result = _sample_orbit_for_frame(traj, 0, 10)
        assert result["label"] == "start"
        result = _sample_orbit_for_frame(traj, 9, 10)
        assert result["label"] == "end"


# ============================================================================
# COMPUTE LAYER TRANSITIONS (centerpiece)
# ============================================================================

class TestComputeLayerTransitions:
    """Test compute_layer_transitions tool"""

    def _make_layer_stack(self, n_layers=3):
        return {
            "layers": [
                {
                    "position": "atmospheric",
                    "content_description": "background",
                    "opacity": 0.40,
                    "blend_mode": "screen",
                    "mask_treatment": "soft_feather",
                    "depth_index": 0,
                },
                {
                    "position": "mid",
                    "content_description": "midground",
                    "opacity": 0.80,
                    "blend_mode": "normal",
                    "mask_treatment": "gradient_reveal",
                    "depth_index": 2,
                },
                {
                    "position": "top",
                    "content_description": "foreground",
                    "opacity": 1.00,
                    "blend_mode": "normal",
                    "mask_treatment": "hard_edge",
                    "depth_index": 3,
                },
            ]
        }

    def test_frame_count_matches_fps_duration(self):
        """total_frames = duration * fps"""
        result = compute_layer_transitions(
            layer_stack=self._make_layer_stack(),
            transition_type=TransitionType.PARALLAX_PUSH,
            duration_seconds=3.0,
            fps=10.0,
        )
        spec = result["transition_spec"]
        assert spec["total_frames"] == 30
        assert len(spec["frames"]) == 30

    def test_parallax_push_depth_rates(self):
        """Deeper layers move slower than foreground"""
        result = compute_layer_transitions(
            layer_stack=self._make_layer_stack(),
            transition_type=TransitionType.PARALLAX_PUSH,
            duration_seconds=2.0,
            fps=10.0,
            camera_movement_pixels=200,
        )
        last_frame = result["transition_spec"]["frames"][-1]
        transforms = {lt["layer_index"]: lt for lt in last_frame["layer_transforms"]}

        # Layer 0 (depth 0, rate 0.15) should move less than layer 2 (depth 3, rate 0.85)
        assert abs(transforms[0]["translate_x"]) < abs(transforms[2]["translate_x"])

    def test_depth_peel_foreground_first(self):
        """Foreground layers should lose more opacity (relative to base) before background"""
        result = compute_layer_transitions(
            layer_stack=self._make_layer_stack(),
            transition_type=TransitionType.DEPTH_PEEL,
            duration_seconds=2.0,
            fps=10.0,
        )
        # At 30% progress (frame 6 of 20), foreground should have lost more opacity
        # relative to its starting value than background
        early_frame = result["transition_spec"]["frames"][6]
        transforms = {lt["layer_index"]: lt for lt in early_frame["layer_transforms"]}
        # Layer 2 (depth 3, foreground) starts at 1.0, layer 0 (depth 0, bg) starts at 0.4
        fg_ratio = transforms[2]["opacity"] / 1.0  # fraction of base retained
        bg_ratio = transforms[0]["opacity"] / 0.4  # fraction of base retained
        assert fg_ratio < bg_ratio, (
            f"Foreground should lose more opacity: fg_ratio={fg_ratio:.3f}, bg_ratio={bg_ratio:.3f}"
        )

    def test_opacity_cascade_starts_at_zero(self):
        """Layers should start near zero opacity"""
        result = compute_layer_transitions(
            layer_stack=self._make_layer_stack(),
            transition_type=TransitionType.OPACITY_CASCADE,
            duration_seconds=2.0,
            fps=10.0,
        )
        first_frame = result["transition_spec"]["frames"][0]
        for lt in first_frame["layer_transforms"]:
            assert lt["opacity"] < 0.01

    def test_mask_wipe_progress_range(self):
        """At least one layer should reach high mask_progress at end"""
        result = compute_layer_transitions(
            layer_stack=self._make_layer_stack(),
            transition_type=TransitionType.MASK_WIPE,
            duration_seconds=2.0,
            fps=10.0,
        )
        last = result["transition_spec"]["frames"][-1]
        max_progress = max(lt["mask_progress"] for lt in last["layer_transforms"])
        assert max_progress > 0.9

    def test_iris_reveal_starts_masked(self):
        """All layers should start masked in iris reveal"""
        result = compute_layer_transitions(
            layer_stack=self._make_layer_stack(),
            transition_type=TransitionType.IRIS_REVEAL,
            duration_seconds=2.0,
            fps=10.0,
        )
        first = result["transition_spec"]["frames"][0]
        for lt in first["layer_transforms"]:
            assert lt["mask_progress"] > 0.9

    def test_blend_breathe_oscillation(self):
        """Opacity should oscillate in blend_breathe"""
        result = compute_layer_transitions(
            layer_stack=self._make_layer_stack(),
            transition_type=TransitionType.BLEND_BREATHE,
            duration_seconds=2.0,
            fps=10.0,
        )
        frames = result["transition_spec"]["frames"]
        # Get opacity of layer 0 across frames
        opacities = [
            next(lt["opacity"] for lt in f["layer_transforms"] if lt["layer_index"] == 0)
            for f in frames
        ]
        # Should have both increases and decreases (oscillation)
        diffs = [opacities[i + 1] - opacities[i] for i in range(len(opacities) - 1)]
        has_increase = any(d > 0 for d in diffs)
        has_decrease = any(d < 0 for d in diffs)
        assert has_increase and has_decrease

    def test_without_orbit_data(self):
        """Transitions work correctly without any orbit data"""
        result = compute_layer_transitions(
            layer_stack=self._make_layer_stack(),
            transition_type=TransitionType.PARALLAX_PUSH,
            duration_seconds=1.0,
            fps=10.0,
        )
        assert result["summary"]["orbit_driven"] is False
        assert "error" not in result

    def test_with_orbit_trajectory(self):
        """Orbit trajectory marks result as orbit-driven"""
        orbit = [{"x": i / 10.0, "y": 0.5} for i in range(11)]
        result = compute_layer_transitions(
            layer_stack=self._make_layer_stack(),
            transition_type=TransitionType.PARALLAX_PUSH,
            duration_seconds=1.0,
            fps=10.0,
            orbit_trajectory=orbit,
        )
        assert result["summary"]["orbit_driven"] is True

    def test_all_transition_types(self):
        """All 6 transition types produce valid output"""
        for tt in TransitionType:
            result = compute_layer_transitions(
                layer_stack=self._make_layer_stack(),
                transition_type=tt,
                duration_seconds=1.0,
                fps=10.0,
            )
            assert "transition_spec" in result
            assert result["transition_spec"]["total_frames"] == 10
            assert len(result["transition_spec"]["frames"]) == 10

    def test_reverse_direction(self):
        """Reverse direction inverts the transition"""
        fwd = compute_layer_transitions(
            layer_stack=self._make_layer_stack(),
            transition_type=TransitionType.PARALLAX_PUSH,
            duration_seconds=1.0,
            fps=10.0,
        )
        rev = compute_layer_transitions(
            layer_stack=self._make_layer_stack(),
            transition_type=TransitionType.PARALLAX_PUSH,
            duration_seconds=1.0,
            fps=10.0,
            transition_direction="reverse",
        )
        fwd_first = fwd["transition_spec"]["frames"][0]["layer_transforms"][0]["translate_x"]
        rev_last = rev["transition_spec"]["frames"][-1]["layer_transforms"][0]["translate_x"]
        assert abs(fwd_first - rev_last) < 1.0

    def test_empty_layers_returns_error(self):
        """Empty layer stack returns error"""
        result = compute_layer_transitions(
            layer_stack={"layers": []},
            transition_type=TransitionType.PARALLAX_PUSH,
        )
        assert "error" in result

    def test_each_frame_has_all_layers(self):
        """Every frame should have a transform for every layer"""
        result = compute_layer_transitions(
            layer_stack=self._make_layer_stack(),
            transition_type=TransitionType.PARALLAX_PUSH,
            duration_seconds=1.0,
            fps=5.0,
        )
        for frame in result["transition_spec"]["frames"]:
            assert len(frame["layer_transforms"]) == 3


# ============================================================================
# TRANSITION PATTERNS ENUMERATION
# ============================================================================

class TestGetTransitionPatterns:
    """Test transition pattern enumeration"""

    def test_returns_all_types(self):
        result = get_transition_patterns()
        assert len(result["transition_patterns"]) == 6

    def test_includes_easing_list(self):
        result = get_transition_patterns()
        assert len(result["easing_functions"]) == 5
        assert "linear" in result["easing_functions"]
        assert "orbit_driven" in result["easing_functions"]

    def test_all_patterns_orbit_compatible(self):
        result = get_transition_patterns()
        for name, config in result["transition_patterns"].items():
            assert config["orbit_compatible"] is True

    def test_all_patterns_have_required_fields(self):
        result = get_transition_patterns()
        for name, config in result["transition_patterns"].items():
            assert "description" in config
            assert "primary_property" in config
            assert "default_easing" in config


# ============================================================================
# AE EXPORT WITH TRANSITIONS
# ============================================================================

class TestExportAeProjectTransitions:
    """Test upgraded export_ae_project with transition_spec"""

    def _make_layer_stack_with_images(self):
        return {
            "layers": [
                {"position": "base", "content_description": "bg", "opacity": 0.8,
                 "blend_mode": "normal", "mask_treatment": "soft_feather"},
                {"position": "top", "content_description": "fg", "opacity": 1.0,
                 "blend_mode": "normal", "mask_treatment": "hard_edge"},
            ],
            "composition_mode": "test_comp",
            "intentionality": "Test transition export"
        }

    def test_backward_compatible(self):
        """Without transition_spec, existing behavior unchanged"""
        result = export_ae_project(
            layer_stack=self._make_layer_stack_with_images(),
            image_sources=["/tmp/bg.png", "/tmp/fg.png"],
        )
        assert result["format"] == "extendscript"
        assert "transition_enabled" not in result
        assert result["parallax_enabled"] is True

    def test_with_transition_spec_extendscript(self):
        """With transition_spec, generates multi-keyframe ExtendScript"""
        stack = self._make_layer_stack_with_images()
        trans = compute_layer_transitions(
            layer_stack=stack,
            transition_type=TransitionType.PARALLAX_PUSH,
            duration_seconds=2.0,
            fps=10.0,
        )
        result = export_ae_project(
            layer_stack=stack,
            image_sources=["/tmp/bg.png", "/tmp/fg.png"],
            transition_spec=trans,
        )
        assert result["format"] == "extendscript"
        assert result["transition_enabled"] is True
        # Script should contain multiple setValueAtTime calls
        assert result["script"].count("setValueAtTime") > 4

    def test_with_transition_spec_metadata_json(self):
        """With transition_spec, metadata includes spec"""
        stack = self._make_layer_stack_with_images()
        trans = compute_layer_transitions(
            layer_stack=stack,
            transition_type=TransitionType.OPACITY_CASCADE,
            duration_seconds=1.0,
            fps=10.0,
        )
        result = export_ae_project(
            layer_stack=stack,
            image_sources=["/tmp/bg.png", "/tmp/fg.png"],
            output_format="metadata_json",
            transition_spec=trans,
        )
        assert result["transition_enabled"] is True
        assert "transition_spec" in result


# ============================================================================
# INTEGRATION TESTS
# ============================================================================

class TestTransitionIntegration:
    """End-to-end: compositional pattern -> transitions -> AE export"""

    def test_parallax_depth_pattern_to_ae(self):
        """Full pipeline from pattern to AE export"""
        # Step 1: Get pattern
        pattern = get_compositional_pattern("parallax_depth_composition")
        layer_stack = pattern["layer_stack"]

        # Step 2: Compute transitions
        trans = compute_layer_transitions(
            layer_stack=layer_stack,
            transition_type=TransitionType.DEPTH_PEEL,
            duration_seconds=5.0,
            fps=24.0,
            easing=EasingFunction.EASE_OUT,
        )
        assert trans["transition_spec"]["total_frames"] == 120
        assert trans["summary"]["layer_count"] == 5

        # Step 3: Export to AE
        images = [f"/tmp/layer_{i}.png" for i in range(5)]
        result = export_ae_project(
            layer_stack=layer_stack,
            image_sources=images,
            transition_spec=trans,
        )
        assert result["transition_enabled"] is True
        assert "Composition" in result["script"]

    def test_orbit_driven_mask_wipe(self):
        """Orbit-driven mask wipe produces angle variation"""
        stack = {
            "layers": [
                {"position": "base", "opacity": 1.0, "blend_mode": "normal",
                 "content_description": "base", "depth_index": 1},
                {"position": "top", "opacity": 1.0, "blend_mode": "normal",
                 "content_description": "top", "depth_index": 3},
            ]
        }
        orbit = [{"x": 0.0, "y": 0.0}, {"x": 1.0, "y": 0.0},
                 {"x": 1.0, "y": 1.0}, {"x": 0.0, "y": 1.0}]
        result = compute_layer_transitions(
            layer_stack=stack,
            transition_type=TransitionType.MASK_WIPE,
            duration_seconds=1.0,
            fps=10.0,
            orbit_trajectory=orbit,
        )
        angles = [
            result["transition_spec"]["frames"][f]["layer_transforms"][0]["mask_angle_degrees"]
            for f in range(len(result["transition_spec"]["frames"]))
        ]
        unique_angles = set(round(a, 1) for a in angles)
        assert len(unique_angles) >= 2

    def test_all_transitions_with_5_layer_pattern(self):
        """Every transition type works with the 5-layer parallax pattern"""
        pattern = get_compositional_pattern("parallax_depth_composition")
        layer_stack = pattern["layer_stack"]

        for tt in TransitionType:
            result = compute_layer_transitions(
                layer_stack=layer_stack,
                transition_type=tt,
                duration_seconds=2.0,
                fps=10.0,
            )
            assert result["summary"]["layer_count"] == 5
            assert len(result["transition_spec"]["frames"]) == 20
            for frame in result["transition_spec"]["frames"]:
                assert len(frame["layer_transforms"]) == 5


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
