"""
Categorical Structure Tests for Layering Visual Vocabulary
Tests the mathematical/categorical properties without requiring MCP server runtime
"""

import pytest
import sys
from pathlib import Path

# Add current directory to path
sys.path.insert(0, str(Path(__file__).parent))

from layering_visual_vocabulary_server import (
    OpacityRange,
    BlendMode,
    StackPosition,
    MaskTreatment,
    DomainVocabulary,
    LayerRelationship,
    OPACITY_MAPPINGS,
    BLEND_DEPTH_EFFECTS,
    STACK_Z_INDEX,
    MASK_FEATHER_RADIUS,
    DOMAIN_TERM_MAPPINGS,
    COMPOSITIONAL_PATTERNS,
)


class TestOpacityMappings:
    """Test opacity range mappings preserve categorical structure"""
    
    def test_opacity_ranges_are_monotonic(self):
        """Verify opacity ranges increase monotonically (no overlaps)"""
        ranges = [
            OPACITY_MAPPINGS[OpacityRange.GHOST],
            OPACITY_MAPPINGS[OpacityRange.REFERENCE],
            OPACITY_MAPPINGS[OpacityRange.DIALOGUE],
            OPACITY_MAPPINGS[OpacityRange.DOMINANT],
            OPACITY_MAPPINGS[OpacityRange.OPAQUE],
        ]
        
        for i in range(len(ranges) - 1):
            assert ranges[i][1] <= ranges[i+1][0], \
                f"Opacity ranges overlap: {ranges[i]} and {ranges[i+1]}"
    
    def test_opacity_bounds(self):
        """All opacity values within [0.0, 1.0]"""
        for opacity_range, (min_val, max_val) in OPACITY_MAPPINGS.items():
            assert 0.0 <= min_val <= 1.0, f"{opacity_range}: min {min_val} out of bounds"
            assert 0.0 <= max_val <= 1.0, f"{opacity_range}: max {max_val} out of bounds"
            assert min_val < max_val, f"{opacity_range}: min >= max"
    
    def test_all_opacity_ranges_defined(self):
        """All OpacityRange enum values have mappings"""
        for opacity_range in OpacityRange:
            assert opacity_range in OPACITY_MAPPINGS, \
                f"Missing mapping for {opacity_range}"


class TestBlendModeSemantics:
    """Test blend mode spatial depth mappings"""
    
    def test_multiply_recedes(self):
        """Multiply should recede spatially"""
        assert BLEND_DEPTH_EFFECTS[BlendMode.MULTIPLY] == "recedes_spatially"
    
    def test_screen_advances(self):
        """Screen should advance spatially"""
        assert BLEND_DEPTH_EFFECTS[BlendMode.SCREEN] == "advances_spatially"
    
    def test_normal_clear_hierarchy(self):
        """Normal blend maintains clear hierarchy"""
        assert BLEND_DEPTH_EFFECTS[BlendMode.NORMAL] == "clear_hierarchy"
    
    def test_overlay_maintains_plane(self):
        """Overlay should maintain spatial plane"""
        assert BLEND_DEPTH_EFFECTS[BlendMode.OVERLAY] == "maintains_plane"
    
    def test_all_blend_modes_defined(self):
        """All BlendMode enum values have depth effects"""
        for blend_mode in BlendMode:
            assert blend_mode in BLEND_DEPTH_EFFECTS, \
                f"Missing depth effect for {blend_mode}"


class TestStackPositionOrdering:
    """Test stack position z-index ordering"""
    
    def test_z_index_monotonic(self):
        """Z-indices should increase in order"""
        positions = [
            StackPosition.ATMOSPHERIC,
            StackPosition.BASE,
            StackPosition.MID,
            StackPosition.TOP,
            StackPosition.FLOATING,
        ]
        
        z_indices = [STACK_Z_INDEX[pos] for pos in positions]
        
        for i in range(len(z_indices) - 1):
            assert z_indices[i] < z_indices[i+1], \
                f"Z-index not monotonic: {positions[i]} ({z_indices[i]}) >= {positions[i+1]} ({z_indices[i+1]})"
    
    def test_all_positions_have_z_index(self):
        """All StackPosition enum values have z-indices"""
        for position in StackPosition:
            assert position in STACK_Z_INDEX, \
                f"Missing z-index for {position}"


class TestMaskTreatments:
    """Test mask treatment specifications"""
    
    def test_hard_edge_zero_feather(self):
        """Hard edge should have zero feather radius"""
        assert MASK_FEATHER_RADIUS[MaskTreatment.HARD_EDGE] == 0
    
    def test_soft_feather_has_radius(self):
        """Soft feather should have positive radius"""
        radius = MASK_FEATHER_RADIUS[MaskTreatment.SOFT_FEATHER]
        assert isinstance(radius, int) and radius > 0
    
    def test_gradient_larger_than_soft(self):
        """Gradient reveal should have larger radius than soft feather"""
        gradient = MASK_FEATHER_RADIUS[MaskTreatment.GRADIENT_REVEAL]
        soft = MASK_FEATHER_RADIUS[MaskTreatment.SOFT_FEATHER]
        assert gradient > soft


class TestDomainVocabularies:
    """Test domain vocabulary mappings"""
    
    def test_architect_vocabulary_complete(self):
        """Architect domain has expected terms"""
        architect_terms = DOMAIN_TERM_MAPPINGS[DomainVocabulary.ARCHITECT]
        
        expected_terms = ["site_context", "program_overlay", "circulation_diagram"]
        for term in expected_terms:
            assert term in architect_terms, f"Missing architect term: {term}"
    
    def test_printmaker_vocabulary_complete(self):
        """Printmaker domain has expected terms"""
        printmaker_terms = DOMAIN_TERM_MAPPINGS[DomainVocabulary.PRINTMAKER]
        
        expected_terms = ["key_plate", "overprint", "ghost_impression"]
        for term in expected_terms:
            assert term in printmaker_terms, f"Missing printmaker term: {term}"
    
    def test_domain_terms_have_required_fields(self):
        """All domain terms have required parameter fields"""
        required_fields = ["opacity", "blend", "position", "mask"]
        
        for domain, terms in DOMAIN_TERM_MAPPINGS.items():
            for term, params in terms.items():
                for field in required_fields:
                    assert field in params, \
                        f"Domain {domain}, term {term} missing field: {field}"
    
    def test_domain_term_opacity_bounds(self):
        """All domain term opacities within [0.0, 1.0]"""
        for domain, terms in DOMAIN_TERM_MAPPINGS.items():
            for term, params in terms.items():
                opacity = params["opacity"]
                assert 0.0 <= opacity <= 1.0, \
                    f"Domain {domain}, term {term}: opacity {opacity} out of bounds"


class TestCompositionalPatterns:
    """Test pre-configured compositional patterns"""
    
    def test_architectural_pattern_exists(self):
        """Architectural site analysis pattern is defined"""
        assert "architectural_site_analysis" in COMPOSITIONAL_PATTERNS
    
    def test_printmaking_pattern_exists(self):
        """Printmaking overprint pattern is defined"""
        assert "printmaking_overprint" in COMPOSITIONAL_PATTERNS
    
    def test_photographic_pattern_exists(self):
        """Photographic double exposure pattern is defined"""
        assert "photographic_double_exposure" in COMPOSITIONAL_PATTERNS
    
    def test_pattern_structure_validity(self):
        """All patterns have required structure"""
        required_fields = ["layers", "intentionality", "domain"]
        
        for pattern_name, pattern in COMPOSITIONAL_PATTERNS.items():
            for field in required_fields:
                assert field in pattern, \
                    f"Pattern {pattern_name} missing field: {field}"
            
            # Check layers structure
            assert isinstance(pattern["layers"], list), \
                f"Pattern {pattern_name}: layers not a list"
            assert len(pattern["layers"]) >= 1, \
                f"Pattern {pattern_name}: no layers defined"
    
    def test_architectural_pattern_layer_count(self):
        """Architectural pattern has expected number of layers"""
        pattern = COMPOSITIONAL_PATTERNS["architectural_site_analysis"]
        assert len(pattern["layers"]) == 4, \
            f"Expected 4 layers, got {len(pattern['layers'])}"
    
    def test_printmaking_uses_multiply(self):
        """Printmaking pattern uses multiply blend for color layers"""
        pattern = COMPOSITIONAL_PATTERNS["printmaking_overprint"]
        
        # Color layers (not key plate) should use multiply
        color_layers = [l for l in pattern["layers"] if l["content"] != "key_plate"]
        for layer in color_layers:
            assert layer["blend"] == BlendMode.MULTIPLY, \
                f"Color layer {layer['content']} should use multiply blend"


class TestCategoricalMorphisms:
    """Test categorical morphism preservation"""
    
    def test_opacity_hierarchy_morphism(self):
        """Morphism: opacity → hierarchy (monotonic)"""
        # Higher opacity should map to higher hierarchy
        # This is enforced by the opacity range definitions
        opacities = [
            (OpacityRange.GHOST, OPACITY_MAPPINGS[OpacityRange.GHOST]),
            (OpacityRange.REFERENCE, OPACITY_MAPPINGS[OpacityRange.REFERENCE]),
            (OpacityRange.DIALOGUE, OPACITY_MAPPINGS[OpacityRange.DIALOGUE]),
            (OpacityRange.DOMINANT, OPACITY_MAPPINGS[OpacityRange.DOMINANT]),
            (OpacityRange.OPAQUE, OPACITY_MAPPINGS[OpacityRange.OPAQUE]),
        ]
        
        # Check monotonicity (already tested above, but documenting morphism)
        for i in range(len(opacities) - 1):
            assert opacities[i][1][0] < opacities[i+1][1][0], \
                "Opacity → hierarchy morphism not monotonic"
    
    def test_blend_depth_morphism(self):
        """Morphism: blend → depth (consistent mapping)"""
        # Multiply → recedes, Screen → advances
        assert BLEND_DEPTH_EFFECTS[BlendMode.MULTIPLY] == "recedes_spatially"
        assert BLEND_DEPTH_EFFECTS[BlendMode.SCREEN] == "advances_spatially"
        
        # These represent the morphism from blend modes to spatial depth
        # Each blend mode maps deterministically to a depth effect
        for blend_mode in BlendMode:
            depth_effect = BLEND_DEPTH_EFFECTS[blend_mode]
            assert isinstance(depth_effect, str), \
                f"Blend → depth morphism not defined for {blend_mode}"
    
    def test_stack_narrative_morphism(self):
        """Morphism: stack → narrative (ordered)"""
        # Stack position maps to reading order
        # Higher z-index = read first in Western culture
        assert STACK_Z_INDEX[StackPosition.FLOATING] > STACK_Z_INDEX[StackPosition.TOP]
        assert STACK_Z_INDEX[StackPosition.TOP] > STACK_Z_INDEX[StackPosition.MID]
        assert STACK_Z_INDEX[StackPosition.MID] > STACK_Z_INDEX[StackPosition.BASE]
        assert STACK_Z_INDEX[StackPosition.BASE] > STACK_Z_INDEX[StackPosition.ATMOSPHERIC]


class TestConstraintValidation:
    """Test categorical constraints"""
    
    def test_no_opacity_overlaps(self):
        """Opacity ranges should not overlap (disjoint sets)"""
        ranges = list(OPACITY_MAPPINGS.values())
        
        for i in range(len(ranges)):
            for j in range(i + 1, len(ranges)):
                min1, max1 = ranges[i]
                min2, max2 = ranges[j]
                
                # Check no overlap
                assert not (min1 < max2 and min2 < max1), \
                    f"Opacity ranges overlap: {ranges[i]} and {ranges[j]}"
    
    def test_z_indices_unique(self):
        """Each stack position has unique z-index"""
        z_indices = list(STACK_Z_INDEX.values())
        assert len(z_indices) == len(set(z_indices)), \
            "Stack positions have duplicate z-indices"
    
    def test_domain_blend_modes_valid(self):
        """All domain term blend modes are valid enum values"""
        for domain, terms in DOMAIN_TERM_MAPPINGS.items():
            for term, params in terms.items():
                blend = params["blend"]
                assert isinstance(blend, BlendMode), \
                    f"Domain {domain}, term {term}: invalid blend mode {blend}"


class TestIntentionalityPreservation:
    """Test that intentionality is preserved in mappings"""
    
    def test_architect_site_context_recedes(self):
        """Architect 'site_context' should recede (multiply blend)"""
        params = DOMAIN_TERM_MAPPINGS[DomainVocabulary.ARCHITECT]["site_context"]
        
        # Should use multiply blend (recedes spatially)
        assert params["blend"] == BlendMode.MULTIPLY
        
        # Should be lower opacity (context, not primary)
        assert params["opacity"] < 0.60
    
    def test_printmaker_key_plate_opaque(self):
        """Printmaker 'key_plate' should be opaque with hard edges"""
        params = DOMAIN_TERM_MAPPINGS[DomainVocabulary.PRINTMAKER]["key_plate"]
        
        # Should be opaque (structure defines everything)
        assert params["opacity"] == 1.00
        
        # Should use normal blend (no interference)
        assert params["blend"] == BlendMode.NORMAL
        
        # Should have hard edges (crisp definition)
        assert params["mask"] == MaskTreatment.HARD_EDGE
    
    def test_photographer_double_exposure_dialogue(self):
        """Photographer 'double_exposure' should use dialogue opacity"""
        params = DOMAIN_TERM_MAPPINGS[DomainVocabulary.PHOTOGRAPHER]["double_exposure"]
        
        # Should be in dialogue range (equal weight)
        assert 0.40 <= params["opacity"] <= 0.70
        
        # Should use screen blend (ethereal glow)
        assert params["blend"] == BlendMode.SCREEN


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
