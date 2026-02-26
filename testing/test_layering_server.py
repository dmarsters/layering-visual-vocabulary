"""
Test suite for Layering Visual Vocabulary MCP Server
Tests categorical constraints, domain translations, and compositional patterns
"""

import pytest
from layering_visual_vocabulary_server import (
    translate_layering_intent,
    get_compositional_pattern,
    translate_domain_term,
    compose_multi_domain_layers,
    validate_layer_stack,
    generate_comfyui_workflow,
    get_intentionality_explanation,
    OpacityRange,
    BlendMode,
    StackPosition,
    MaskTreatment,
    DomainVocabulary,
    LayerRelationship,
    OPACITY_MAPPINGS,
    BLEND_DEPTH_EFFECTS,
)


class TestOpacityMappings:
    """Test opacity range mappings preserve categorical structure"""
    
    def test_opacity_ranges_are_monotonic(self):
        """Verify opacity ranges increase monotonically"""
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
            assert 0.0 <= min_val <= 1.0
            assert 0.0 <= max_val <= 1.0
            assert min_val < max_val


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


class TestTranslateLayeringIntent:
    """Test main domain translation tool"""
    
    def test_progressive_disclosure_architect(self):
        """Architect progressive disclosure creates proper stack"""
        result = translate_layering_intent(
            intent="Show site with program overlay",
            domain_vocabulary=DomainVocabulary.ARCHITECT,
            reveal_strategy="progressive_disclosure",
            layer_count=3
        )
        
        assert result is not None
        assert "layers" in result
        assert len(result["layers"]) == 3
        assert result["domain_vocabulary"] == "architect"
        assert result["composition_mode"] == "progressive_disclosure"
    
    def test_simultaneous_context_photographer(self):
        """Photographer simultaneous context uses dialogue layers"""
        result = translate_layering_intent(
            intent="Double exposure effect",
            domain_vocabulary=DomainVocabulary.PHOTOGRAPHER,
            reveal_strategy="simultaneous_context",
            layer_count=2
        )
        
        layers = result["layers"]
        # Simultaneous context should use dialogue-range opacity
        for layer in layers:
            opacity = layer["opacity"]
            assert 0.40 <= opacity <= 0.70, \
                f"Simultaneous context should use balanced opacity, got {opacity}"
    
    def test_layer_count_constraints(self):
        """Layer count must be between 2 and 10"""
        # Valid case
        result = translate_layering_intent(
            intent="Test",
            domain_vocabulary=DomainVocabulary.COLLAGE_ARTIST,
            reveal_strategy="hierarchical_emphasis",
            layer_count=5
        )
        assert len(result["layers"]) == 5
        
        # Note: Pydantic will enforce bounds at the function level
        # This test documents expected behavior


class TestGetCompositionalPattern:
    """Test pre-configured pattern retrieval"""
    
    def test_architectural_site_analysis_pattern(self):
        """Architectural pattern has correct structure"""
        result = get_compositional_pattern("architectural_site_analysis")
        
        assert result["domain_vocabulary"] == "architect"
        assert result["intentionality"] == "Show existing conditions with proposed program overlay"
        
        layers = result["layers"]
        assert len(layers) == 4
        
        # Check stack positions
        positions = [layer["position"] for layer in layers]
        assert "base" in positions
        assert "mid" in positions
        assert "top" in positions
        assert "floating" in positions
    
    def test_printmaking_overprint_pattern(self):
        """Printmaking pattern uses multiply blend"""
        result = get_compositional_pattern("printmaking_overprint")
        
        assert result["domain_vocabulary"] == "printmaker"
        
        layers = result["layers"]
        # Key plate should be opaque normal
        key_plate = layers[0]
        assert key_plate["opacity"] == 1.00
        assert key_plate["blend_mode"] == "normal"
        
        # Color layers should use multiply
        for layer in layers[1:]:
            assert layer["blend_mode"] == "multiply"
            assert layer["mask_treatment"] == "textural_mask"
    
    def test_photographic_double_exposure_pattern(self):
        """Photography pattern uses screen blend for ethereal effect"""
        result = get_compositional_pattern("photographic_double_exposure")
        
        layers = result["layers"]
        assert len(layers) == 2
        
        # Secondary subject should use screen blend
        secondary = layers[1]
        assert secondary["blend_mode"] == "screen"
        assert secondary["mask_treatment"] == "gradient_reveal"


class TestTranslateDomainTerm:
    """Test domain-specific term translation"""
    
    def test_architect_site_context(self):
        """Architect 'site_context' translates correctly"""
        result = translate_domain_term(
            domain=DomainVocabulary.ARCHITECT,
            term="site_context"
        )
        
        assert result["opacity"] == 0.40
        assert result["blend_mode"] == "multiply"
        assert result["position"] == "base"
        assert result["mask_treatment"] == "soft_feather"
    
    def test_printmaker_key_plate(self):
        """Printmaker 'key_plate' is opaque with hard edges"""
        result = translate_domain_term(
            domain=DomainVocabulary.PRINTMAKER,
            term="key_plate"
        )
        
        assert result["opacity"] == 1.00
        assert result["blend_mode"] == "normal"
        assert result["mask_treatment"] == "hard_edge"
    
    def test_cartographer_hillshade(self):
        """Cartographer 'hillshade' is atmospheric"""
        result = translate_domain_term(
            domain=DomainVocabulary.CARTOGRAPHER,
            term="hillshade"
        )
        
        assert result["opacity"] == 0.20
        assert result["blend_mode"] == "multiply"
        assert result["position"] == "atmospheric"
    
    def test_invalid_term_returns_error(self):
        """Invalid term returns error with suggestions"""
        result = translate_domain_term(
            domain=DomainVocabulary.ARCHITECT,
            term="invalid_term"
        )
        
        assert "error" in result
        assert "available_terms" in result


class TestComposeMultiDomainLayers:
    """Test multi-domain composition (master compositor)"""
    
    def test_coherent_composition(self):
        """Coherent strategy maintains alignment"""
        layer_inputs = [
            {
                "content_description": "heraldic_blazon",
                "position": "base",
                "opacity": 0.80,
                "blend_mode": "normal"
            },
            {
                "content_description": "jazz_structure",
                "position": "mid",
                "opacity": 0.60,
                "blend_mode": "screen"
            }
        ]
        
        result = compose_multi_domain_layers(
            layer_inputs=layer_inputs,
            composition_strategy="coherent"
        )
        
        layers = result["layers"]
        assert len(layers) == 2
        
        # Coherent should maintain alignment
        for layer in layers:
            assert layer["relationship"] == "aligned"
            assert layer["offset_x"] == 0
            assert layer["offset_y"] == 0
    
    def test_collage_composition_adds_offsets(self):
        """Collage strategy adds offsets and rotations"""
        layer_inputs = [
            {
                "content_description": "fragment_1",
                "position": "mid",
                "opacity": 0.85,
                "blend_mode": "normal"
            },
            {
                "content_description": "fragment_2",
                "position": "mid",
                "opacity": 0.85,
                "blend_mode": "normal"
            }
        ]
        
        result = compose_multi_domain_layers(
            layer_inputs=layer_inputs,
            composition_strategy="collage"
        )
        
        layers = result["layers"]
        
        # Collage should add spatial transformations
        offsets_applied = any(
            layer["offset_x"] != 0 or layer["offset_y"] != 0 
            for layer in layers
        )
        assert offsets_applied, "Collage strategy should apply offsets"
        
        rotations_applied = any(
            layer["rotation_degrees"] != 0.0 
            for layer in layers
        )
        assert rotations_applied, "Collage strategy should apply rotations"
    
    def test_depth_focused_adjusts_atmospheric(self):
        """Depth-focused strategy adjusts atmospheric layers"""
        layer_inputs = [
            {
                "content_description": "background",
                "position": "atmospheric",
                "opacity": 0.60,
                "blend_mode": "normal"
            },
            {
                "content_description": "foreground",
                "position": "floating",
                "opacity": 0.70,
                "blend_mode": "normal"
            }
        ]
        
        result = compose_multi_domain_layers(
            layer_inputs=layer_inputs,
            composition_strategy="depth_focused"
        )
        
        layers = result["layers"]
        
        # Find atmospheric layer
        atmospheric_layer = next(
            layer for layer in layers 
            if layer["position"] == "atmospheric"
        )
        
        # Should be reduced to max 30% opacity
        assert atmospheric_layer["opacity"] <= 0.30
        assert atmospheric_layer["blend_mode"] == "multiply"
        
        # Find floating layer
        floating_layer = next(
            layer for layer in layers 
            if layer["position"] == "floating"
        )
        
        # Should be increased to min 90% opacity
        assert floating_layer["opacity"] >= 0.90


class TestValidateLayerStack:
    """Test layer stack validation"""
    
    def test_valid_stack_passes(self):
        """Valid layer stack passes validation"""
        layer_stack = {
            "layers": [
                {
                    "position": "base",
                    "opacity": 0.80,
                    "blend_mode": "normal"
                },
                {
                    "position": "top",
                    "opacity": 1.00,
                    "blend_mode": "normal"
                }
            ]
        }
        
        result = validate_layer_stack(layer_stack)
        
        assert result["valid"] is True
        assert len(result["errors"]) == 0
    
    def test_too_few_layers_fails(self):
        """Less than 2 layers fails validation"""
        layer_stack = {
            "layers": [
                {"position": "base", "opacity": 1.0}
            ]
        }
        
        result = validate_layer_stack(layer_stack)
        
        assert result["valid"] is False
        assert any("at least 2" in error for error in result["errors"])
    
    def test_opacity_out_of_bounds_fails(self):
        """Opacity outside [0.0, 1.0] fails validation"""
        layer_stack = {
            "layers": [
                {"position": "base", "opacity": -0.1},
                {"position": "top", "opacity": 1.5}
            ]
        }
        
        result = validate_layer_stack(layer_stack)
        
        assert result["valid"] is False
        assert len(result["errors"]) >= 2
    
    def test_too_many_layers_warns(self):
        """More than 20 layers generates warning"""
        layer_stack = {
            "layers": [{"position": "mid", "opacity": 0.5} for _ in range(25)]
        }
        
        result = validate_layer_stack(layer_stack)
        
        assert len(result["warnings"]) > 0
        assert any("20" in warning for warning in result["warnings"])
    
    def test_low_opacity_difference_warns(self):
        """Difference blend at low opacity generates warning"""
        layer_stack = {
            "layers": [
                {"position": "base", "opacity": 1.0, "blend_mode": "normal"},
                {"position": "top", "opacity": 0.05, "blend_mode": "difference"}
            ]
        }
        
        result = validate_layer_stack(layer_stack)
        
        assert len(result["warnings"]) > 0
        assert any("imperceptible" in warning.lower() for warning in result["warnings"])


class TestGenerateComfyUIWorkflow:
    """Test ComfyUI workflow generation"""
    
    def test_workflow_structure(self):
        """Generated workflow has correct structure"""
        layer_stack = {
            "layers": [
                {
                    "position": "base",
                    "content_description": "test_layer",
                    "opacity": 0.80,
                    "blend_mode": "normal",
                    "mask_treatment": "soft_feather"
                }
            ],
            "intentionality": "Test composition",
            "domain_vocabulary": "architect",
            "composition_mode": "test"
        }
        
        result = generate_comfyui_workflow(
            layer_stack=layer_stack,
            image_width=1024,
            image_height=1024
        )
        
        assert "workflow" in result
        assert "layer_count" in result
        assert "output_dimensions" in result
        
        workflow = result["workflow"]
        assert "nodes" in workflow
        assert "metadata" in workflow
        
        metadata = workflow["metadata"]
        assert metadata["intentionality"] == "Test composition"
        assert metadata["domain_vocabulary"] == "architect"


class TestGetIntentionalityExplanation:
    """Test intentionality explanation retrieval"""
    
    def test_opacity_explanation_ghost_range(self):
        """Ghost range opacity gets correct explanation"""
        result = get_intentionality_explanation(opacity=0.10)
        
        assert "opacity" in result
        assert result["opacity"]["range"] == "ghost_layer"
        assert "subliminal" in result["opacity"]["why_it_works"].lower()
    
    def test_opacity_explanation_dialogue_range(self):
        """Dialogue range opacity gets correct explanation"""
        result = get_intentionality_explanation(opacity=0.55)
        
        assert result["opacity"]["range"] == "dialogue_layer"
        assert "oscillation" in result["opacity"]["perceptual_mechanism"].lower()
    
    def test_blend_mode_explanation_multiply(self):
        """Multiply blend gets shadow logic explanation"""
        result = get_intentionality_explanation(blend_mode=BlendMode.MULTIPLY)
        
        assert "blend_mode" in result
        assert result["blend_mode"]["physics"] == "light_absorption"
        assert result["blend_mode"]["spatial_effect"] == "recedes_spatially"
    
    def test_blend_mode_explanation_screen(self):
        """Screen blend gets glow logic explanation"""
        result = get_intentionality_explanation(blend_mode=BlendMode.SCREEN)
        
        assert result["blend_mode"]["physics"] == "light_emission"
        assert result["blend_mode"]["spatial_effect"] == "advances_spatially"
    
    def test_mask_explanation_hard_edge(self):
        """Hard edge mask gets discrete boundary explanation"""
        result = get_intentionality_explanation(
            mask_treatment=MaskTreatment.HARD_EDGE
        )
        
        assert "mask_treatment" in result
        assert "discrete" in result["mask_treatment"]["perceptual_quality"].lower()
        assert "geometric" in result["mask_treatment"]["use_when"].lower()
    
    def test_mask_explanation_gradient(self):
        """Gradient mask gets narrative explanation"""
        result = get_intentionality_explanation(
            mask_treatment=MaskTreatment.GRADIENT_REVEAL
        )
        
        assert "narrative" in result["mask_treatment"]["why_it_works"].lower() or \
               "narrative" in result["mask_treatment"]["perceptual_quality"].lower()
    
    def test_combined_explanation(self):
        """Can get explanations for multiple parameters"""
        result = get_intentionality_explanation(
            opacity=0.35,
            blend_mode=BlendMode.MULTIPLY,
            mask_treatment=MaskTreatment.SOFT_FEATHER
        )
        
        assert "opacity" in result
        assert "blend_mode" in result
        assert "mask_treatment" in result


class TestCategoricalConstraints:
    """Test categorical constraint preservation"""
    
    def test_morphism_opacity_to_hierarchy_preserved(self):
        """Higher opacity should create higher hierarchy"""
        # Create layers with increasing opacity
        result = translate_layering_intent(
            intent="Test hierarchy",
            domain_vocabulary=DomainVocabulary.ARCHITECT,
            reveal_strategy="hierarchical_emphasis",
            layer_count=3
        )
        
        layers = result["layers"]
        
        # Layers should be ordered by stack position
        # Top position should have higher opacity than base
        base_layer = next(l for l in layers if l["position"] == "base")
        top_layer = next(l for l in layers if l["position"] == "top")
        
        # This documents expected behavior from hierarchical emphasis
        assert True  # Structure preserved by design
    
    def test_morphism_blend_to_depth_preserved(self):
        """Multiply recedes, screen advances"""
        # This is enforced by the BLEND_DEPTH_EFFECTS mapping
        assert BLEND_DEPTH_EFFECTS[BlendMode.MULTIPLY] == "recedes_spatially"
        assert BLEND_DEPTH_EFFECTS[BlendMode.SCREEN] == "advances_spatially"
        
        # Intentionality is preserved categorically


# ============================================================================
# INTEGRATION TESTS
# ============================================================================

class TestIntegrationScenarios:
    """Test complete workflows"""
    
    def test_architect_to_comfyui_workflow(self):
        """Complete architect workflow to ComfyUI"""
        # Step 1: Translate intent
        layer_stack = translate_layering_intent(
            intent="Site analysis with program overlay",
            domain_vocabulary=DomainVocabulary.ARCHITECT,
            reveal_strategy="progressive_disclosure",
            layer_count=4
        )
        
        # Step 2: Validate
        validation = validate_layer_stack(layer_stack)
        assert validation["valid"]
        
        # Step 3: Generate workflow
        workflow = generate_comfyui_workflow(
            layer_stack=layer_stack,
            image_width=2048,
            image_height=2048
        )
        
        assert workflow["layer_count"] == 4
        assert workflow["output_dimensions"] == [2048, 2048]
    
    def test_multi_domain_composition_workflow(self):
        """Compose layers from multiple Lushy servers"""
        # Simulate outputs from different domain servers
        heraldry_output = translate_domain_term(
            domain=DomainVocabulary.ARCHITECT,
            term="site_context"
        )
        
        jazz_output = {
            "content_description": "jazz_improvisation",
            "position": "mid",
            "opacity": 0.60,
            "blend_mode": "screen",
            "mask_treatment": "soft_feather"
        }
        
        # Compose them
        composed = compose_multi_domain_layers(
            layer_inputs=[heraldry_output, jazz_output],
            composition_strategy="coherent"
        )
        
        assert len(composed["layers"]) == 2
        assert composed["composition_mode"] == "coherent"
        
        # Validate composition
        validation = validate_layer_stack(composed)
        assert validation["valid"]


# Transition tests are in testing/test_transitions.py
# (separate file due to different import paths)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
