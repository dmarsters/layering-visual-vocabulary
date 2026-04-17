"""
LAYERING VISUAL VOCABULARY - LAYER 3: MCP SERVER IMPLEMENTATION
Purpose: Translate domain-specific layering vocabulary into visual parameters
Framework: FastMCP server with categorical validation
Enhancement: Two-pass alpha channel extraction for true transparency
Enhancement: After Effects project export for parallax motion workflows
"""

from typing import Dict, Any, List, Literal, Optional, Tuple
from pydantic import BaseModel, Field
from enum import Enum
import math
import yaml
import json
import xml.etree.ElementTree as ET
from xml.dom import minidom

# FastMCP import
from fastmcp import FastMCP

# Initialize MCP server
mcp = FastMCP("Layering Visual Vocabulary")

# ============================================================================
# PYDANTIC MODELS FOR TYPE SAFETY
# ============================================================================

class OpacityRange(str, Enum):
    """Opacity semantic ranges"""
    GHOST = "ghost_layer"  # 5-15%
    REFERENCE = "reference_layer"  # 25-40%
    DIALOGUE = "dialogue_layer"  # 50-60%
    DOMINANT = "dominant_layer"  # 70-85%
    OPAQUE = "opaque_layer"  # 90-100%

class BlendMode(str, Enum):
    """Blend mode operations"""
    MULTIPLY = "multiply"
    SCREEN = "screen"
    OVERLAY = "overlay"
    DIFFERENCE = "difference"
    NORMAL = "normal"
    COLOR_BURN = "color_burn"
    COLOR_DODGE = "color_dodge"

class StackPosition(str, Enum):
    """Vertical layer ordering"""
    ATMOSPHERIC = "atmospheric"  # z=0
    BASE = "base"  # z=1
    MID = "mid"  # z=2
    TOP = "top"  # z=3
    FLOATING = "floating"  # z=4

class MaskTreatment(str, Enum):
    """Edge quality and reveal strategy"""
    HARD_EDGE = "hard_edge"
    SOFT_FEATHER = "soft_feather"
    GRADIENT_REVEAL = "gradient_reveal"
    TEXTURAL_MASK = "textural_mask"
    DATA_DRIVEN = "data_driven"
    TWO_PASS_ALPHA = "two_pass_alpha"  # True transparency via mathematical extraction

class LayerRelationship(str, Enum):
    """Spatial/temporal connections"""
    ALIGNED = "aligned"
    OFFSET = "offset"
    ROTATED = "rotated"
    SCALED = "scaled"
    TEMPORAL_SEQUENCE = "temporal_sequence"

class DomainVocabulary(str, Enum):
    """Domain expert types"""
    ARCHITECT = "architect"
    PRINTMAKER = "printmaker"
    CARTOGRAPHER = "cartographer"
    PHOTOGRAPHER = "photographer"
    MOTION_DESIGNER = "motion_designer"
    COLLAGE_ARTIST = "collage_artist"

class LayerSpecification(BaseModel):
    """Single layer configuration"""
    position: StackPosition
    content_description: str
    opacity: float = Field(ge=0.0, le=1.0)
    blend_mode: BlendMode
    mask_treatment: MaskTreatment
    relationship: Optional[LayerRelationship] = None
    offset_x: Optional[int] = 0
    offset_y: Optional[int] = 0
    rotation_degrees: Optional[float] = 0.0
    scale_factor: Optional[float] = 1.0
    require_true_alpha: Optional[bool] = False  # Trigger two-pass technique

class LayerStackOutput(BaseModel):
    """Complete layer stack configuration"""
    layers: List[LayerSpecification]
    intentionality: str
    domain_vocabulary: DomainVocabulary
    composition_mode: str


# ============================================================================
# TRANSITION MODELS (orbit-driven video transitions)
# ============================================================================

class TransitionType(str, Enum):
    """Available transition animation types"""
    PARALLAX_PUSH = "parallax_push"
    DEPTH_PEEL = "depth_peel"
    IRIS_REVEAL = "iris_reveal"
    BLEND_BREATHE = "blend_breathe"
    OPACITY_CASCADE = "opacity_cascade"
    MASK_WIPE = "mask_wipe"

class EasingFunction(str, Enum):
    """Easing curve types for transition timing"""
    LINEAR = "linear"
    EASE_IN = "ease_in"
    EASE_OUT = "ease_out"
    EASE_IN_OUT = "ease_in_out"
    ORBIT_DRIVEN = "orbit_driven"

class LayerTransform(BaseModel):
    """Per-frame per-layer transform specification"""
    layer_index: int
    translate_x: float = 0.0
    translate_y: float = 0.0
    scale: float = 1.0
    rotation_degrees: float = 0.0
    opacity: float = Field(ge=0.0, le=1.0, default=1.0)
    blend_mode: BlendMode = BlendMode.NORMAL
    mask_angle_degrees: float = 0.0
    mask_progress: float = Field(ge=0.0, le=1.0, default=0.0)
    blur_amount: float = 0.0
    z_depth: float = 0.0

class TransitionFrame(BaseModel):
    """All layers at one point in time"""
    frame_index: int
    time_seconds: float
    phase_pct: float = 0.0
    layer_transforms: List[LayerTransform]

class TransitionSpec(BaseModel):
    """Complete transition specification"""
    transition_type: TransitionType
    duration_seconds: float
    fps: float
    total_frames: int
    easing: EasingFunction
    frames: List[TransitionFrame]
    metadata: Dict[str, Any] = {}


# ============================================================================
# CATEGORICAL MAPPINGS (from Layer 1 olog)
# ============================================================================

OPACITY_MAPPINGS = {
    OpacityRange.GHOST: (0.05, 0.15),
    OpacityRange.REFERENCE: (0.25, 0.40),
    OpacityRange.DIALOGUE: (0.50, 0.60),
    OpacityRange.DOMINANT: (0.70, 0.85),
    OpacityRange.OPAQUE: (0.90, 1.00),
}

BLEND_DEPTH_EFFECTS = {
    BlendMode.MULTIPLY: "recedes_spatially",
    BlendMode.SCREEN: "advances_spatially",
    BlendMode.OVERLAY: "maintains_plane",
    BlendMode.DIFFERENCE: "flattens_ambiguously",
    BlendMode.NORMAL: "clear_hierarchy",
    BlendMode.COLOR_BURN: "deep_recession",
    BlendMode.COLOR_DODGE: "strong_advancement",
}

STACK_Z_INDEX = {
    StackPosition.ATMOSPHERIC: 0,
    StackPosition.BASE: 1,
    StackPosition.MID: 2,
    StackPosition.TOP: 3,
    StackPosition.FLOATING: 4,
}

MASK_FEATHER_RADIUS = {
    MaskTreatment.HARD_EDGE: 0,
    MaskTreatment.SOFT_FEATHER: 25,
    MaskTreatment.GRADIENT_REVEAL: 100,
    MaskTreatment.TEXTURAL_MASK: "varies",
    MaskTreatment.DATA_DRIVEN: "parameter_controlled",
    MaskTreatment.TWO_PASS_ALPHA: "mathematical_extraction",
}

# Blend modes that benefit from true alpha
ALPHA_CRITICAL_BLENDS = {
    BlendMode.MULTIPLY,
    BlendMode.SCREEN,
    BlendMode.COLOR_BURN,
    BlendMode.COLOR_DODGE,
}

# After Effects blend mode mapping
AE_BLEND_MODE_MAP = {
    BlendMode.NORMAL: "BlendingMode.NORMAL",
    BlendMode.MULTIPLY: "BlendingMode.MULTIPLY",
    BlendMode.SCREEN: "BlendingMode.SCREEN",
    BlendMode.OVERLAY: "BlendingMode.OVERLAY",
    BlendMode.DIFFERENCE: "BlendingMode.DIFFERENCE",
    BlendMode.COLOR_BURN: "BlendingMode.COLOR_BURN",
    BlendMode.COLOR_DODGE: "BlendingMode.COLOR_DODGE",
}

# Parallax translation rate mapping based on depth
# Distant layers move slower, near layers move faster relative to camera
PARALLAX_DEPTH_RATES = {
    0: 0.15,   # atmospheric/distant - very slow
    1: 0.35,   # base/background - slow
    2: 0.60,   # mid - moderate
    3: 0.85,   # top/foreground - fast
    4: 1.20,   # floating/near foreground - fastest
}

# Domain vocabulary term mappings
DOMAIN_TERM_MAPPINGS = {
    DomainVocabulary.ARCHITECT: {
        "site_context": {
            "opacity": 0.40,
            "blend": BlendMode.MULTIPLY,
            "position": StackPosition.BASE,
            "mask": MaskTreatment.SOFT_FEATHER
        },
        "program_overlay": {
            "opacity": 0.60,
            "blend": BlendMode.SCREEN,
            "position": StackPosition.MID,
            "mask": MaskTreatment.GRADIENT_REVEAL
        },
        "circulation_diagram": {
            "opacity": 0.80,
            "blend": BlendMode.NORMAL,
            "position": StackPosition.TOP,
            "mask": MaskTreatment.HARD_EDGE
        },
    },
    DomainVocabulary.PRINTMAKER: {
        "key_plate": {
            "opacity": 1.00,
            "blend": BlendMode.NORMAL,
            "position": StackPosition.BASE,
            "mask": MaskTreatment.HARD_EDGE
        },
        "overprint": {
            "opacity": 0.40,
            "blend": BlendMode.MULTIPLY,
            "position": StackPosition.MID,
            "mask": MaskTreatment.TEXTURAL_MASK
        },
        "ghost_impression": {
            "opacity": 0.15,
            "blend": BlendMode.MULTIPLY,
            "position": StackPosition.ATMOSPHERIC,
            "mask": MaskTreatment.SOFT_FEATHER
        },
    },
    DomainVocabulary.CARTOGRAPHER: {
        "base_map": {
            "opacity": 0.80,
            "blend": BlendMode.NORMAL,
            "position": StackPosition.BASE,
            "mask": MaskTreatment.HARD_EDGE
        },
        "thematic_overlay": {
            "opacity": 0.60,
            "blend": BlendMode.SCREEN,
            "position": StackPosition.MID,
            "mask": MaskTreatment.DATA_DRIVEN
        },
        "hillshade": {
            "opacity": 0.20,
            "blend": BlendMode.MULTIPLY,
            "position": StackPosition.ATMOSPHERIC,
            "mask": MaskTreatment.SOFT_FEATHER
        },
    },
    DomainVocabulary.PHOTOGRAPHER: {
        "double_exposure": {
            "opacity": 0.50,
            "blend": BlendMode.SCREEN,
            "position": StackPosition.MID,
            "mask": MaskTreatment.TWO_PASS_ALPHA,
            "require_true_alpha": True
        },
        "texture_overlay": {
            "opacity": 0.30,
            "blend": BlendMode.OVERLAY,
            "position": StackPosition.TOP,
            "mask": MaskTreatment.TEXTURAL_MASK
        },
        "vignette": {
            "opacity": 0.40,
            "blend": BlendMode.MULTIPLY,
            "position": StackPosition.TOP,
            "mask": MaskTreatment.GRADIENT_REVEAL
        },
        "subject_isolation": {
            "opacity": 1.00,
            "blend": BlendMode.NORMAL,
            "position": StackPosition.FLOATING,
            "mask": MaskTreatment.TWO_PASS_ALPHA,
            "require_true_alpha": True
        },
    },
    DomainVocabulary.COLLAGE_ARTIST: {
        "cutout_element": {
            "opacity": 1.00,
            "blend": BlendMode.NORMAL,
            "position": StackPosition.MID,
            "mask": MaskTreatment.TWO_PASS_ALPHA,
            "require_true_alpha": True
        },
        "torn_paper_edge": {
            "opacity": 0.85,
            "blend": BlendMode.MULTIPLY,
            "position": StackPosition.TOP,
            "mask": MaskTreatment.TEXTURAL_MASK
        },
    },
}

# ============================================================================
# COMPOSITIONAL PATTERNS (from Layer 1)
# ============================================================================

COMPOSITIONAL_PATTERNS = {
    "architectural_site_analysis": {
        "layers": [
            {
                "position": StackPosition.BASE,
                "content": "aerial_photograph",
                "opacity": 0.60,
                "blend": BlendMode.NORMAL,
                "mask": MaskTreatment.SOFT_FEATHER
            },
            {
                "position": StackPosition.MID,
                "content": "property_boundaries",
                "opacity": 0.70,
                "blend": BlendMode.MULTIPLY,
                "mask": MaskTreatment.HARD_EDGE
            },
            {
                "position": StackPosition.TOP,
                "content": "building_footprint",
                "opacity": 0.85,
                "blend": BlendMode.NORMAL,
                "mask": MaskTreatment.HARD_EDGE
            },
        ],
        "intentionality": "Establish spatial context before proposing intervention",
        "domain_vocabulary": DomainVocabulary.ARCHITECT
    },
    
    "printmaking_registration": {
        "layers": [
            {
                "position": StackPosition.BASE,
                "content": "key_plate_linework",
                "opacity": 1.00,
                "blend": BlendMode.NORMAL,
                "mask": MaskTreatment.HARD_EDGE
            },
            {
                "position": StackPosition.MID,
                "content": "cyan_plate",
                "opacity": 0.40,
                "blend": BlendMode.MULTIPLY,
                "mask": MaskTreatment.TEXTURAL_MASK
            },
            {
                "position": StackPosition.MID,
                "content": "magenta_plate",
                "opacity": 0.40,
                "blend": BlendMode.MULTIPLY,
                "mask": MaskTreatment.TEXTURAL_MASK
            },
        ],
        "intentionality": "Mimic subtractive color mixing through multiply blends",
        "domain_vocabulary": DomainVocabulary.PRINTMAKER
    },
    
    "photographic_double_exposure": {
        "layers": [
            {
                "position": StackPosition.BASE,
                "content": "portrait_subject",
                "opacity": 0.50,
                "blend": BlendMode.SCREEN,
                "mask": MaskTreatment.TWO_PASS_ALPHA,
                "require_true_alpha": True
            },
            {
                "position": StackPosition.MID,
                "content": "landscape_scene",
                "opacity": 0.50,
                "blend": BlendMode.SCREEN,
                "mask": MaskTreatment.TWO_PASS_ALPHA,
                "require_true_alpha": True
            },
        ],
        "intentionality": "Equal visual weight creates perceptual oscillation",
        "domain_vocabulary": DomainVocabulary.PHOTOGRAPHER
    },
    
    "transparent_asset_production": {
        "description": "Generate reusable assets with true alpha channels for flexible compositing",
        "use_two_pass": True,
        "layers": [
            {
                "position": StackPosition.FLOATING,
                "content": "primary_subject",
                "opacity": 1.00,
                "blend": BlendMode.NORMAL,
                "mask": MaskTreatment.TWO_PASS_ALPHA,
                "require_true_alpha": True
            }
        ],
        "intentionality": "Eliminate color contamination for clean substrate integration",
        "domain_vocabulary": DomainVocabulary.COLLAGE_ARTIST,
        "cost_impact": "2x inference cost, eliminates post-processing cleanup",
        "quality_benefit": "No halos, proper semi-transparency (glass, shadows)"
    },
    
    "parallax_depth_composition": {
        "description": "Multi-layer depth composition for parallax motion effects",
        "use_for_motion": True,
        "layers": [
            {
                "position": StackPosition.ATMOSPHERIC,
                "content": "distant_background",
                "opacity": 0.40,
                "blend": BlendMode.SCREEN,
                "mask": MaskTreatment.SOFT_FEATHER,
                "depth_index": 0
            },
            {
                "position": StackPosition.BASE,
                "content": "mid_background",
                "opacity": 0.65,
                "blend": BlendMode.NORMAL,
                "mask": MaskTreatment.SOFT_FEATHER,
                "depth_index": 1
            },
            {
                "position": StackPosition.MID,
                "content": "midground_elements",
                "opacity": 0.80,
                "blend": BlendMode.NORMAL,
                "mask": MaskTreatment.GRADIENT_REVEAL,
                "depth_index": 2
            },
            {
                "position": StackPosition.TOP,
                "content": "primary_subject",
                "opacity": 1.00,
                "blend": BlendMode.NORMAL,
                "mask": MaskTreatment.TWO_PASS_ALPHA,
                "require_true_alpha": True,
                "depth_index": 3
            },
            {
                "position": StackPosition.FLOATING,
                "content": "foreground_framing",
                "opacity": 0.85,
                "blend": BlendMode.MULTIPLY,
                "mask": MaskTreatment.SOFT_FEATHER,
                "depth_index": 4
            },
        ],
        "intentionality": "Depth-graded layers enable differential translation rates for parallax motion",
        "domain_vocabulary": DomainVocabulary.PHOTOGRAPHER,
        "parallax_notes": "Translation rate scales with depth_index: distant=0.15x, near=1.2x"
    },
}

# ============================================================================
# TRANSITION CONSTANTS (orbit-driven video transitions)
# ============================================================================

TRANSITION_PATTERNS_CONFIG = {
    TransitionType.PARALLAX_PUSH: {
        "description": "Depth-differential horizontal pan using PARALLAX_DEPTH_RATES",
        "primary_property": "translate_x",
        "default_easing": EasingFunction.EASE_IN_OUT,
        "depth_dependent": True,
        "camera_movement_axis": "x",
    },
    TransitionType.DEPTH_PEEL: {
        "description": "Layers separate along z-axis sequentially, foreground peels first",
        "primary_property": "scale",
        "default_easing": EasingFunction.EASE_OUT,
        "depth_dependent": True,
        "peel_direction": "front_to_back",
        "stagger_fraction": 0.15,
        "max_scale_offset": 0.15,
    },
    TransitionType.IRIS_REVEAL: {
        "description": "Circular mask expanding from center, layer by layer",
        "primary_property": "mask_progress",
        "default_easing": EasingFunction.EASE_IN_OUT,
        "depth_dependent": False,
        "reveal_order": "back_to_front",
        "stagger_fraction": 0.15,
    },
    TransitionType.BLEND_BREATHE: {
        "description": "Blend mode oscillation via opacity crossfade between mode-pairs",
        "primary_property": "opacity",
        "default_easing": EasingFunction.LINEAR,
        "depth_dependent": False,
        "breathe_cycles": 2,
    },
    TransitionType.OPACITY_CASCADE: {
        "description": "Sequential opacity ramp from specified direction",
        "primary_property": "opacity",
        "default_easing": EasingFunction.EASE_IN,
        "depth_dependent": True,
        "cascade_direction": "front_to_back",
        "stagger_fraction": 0.20,
    },
    TransitionType.MASK_WIPE: {
        "description": "Directional linear wipe with orbit-driven angle",
        "primary_property": "mask_progress",
        "default_easing": EasingFunction.LINEAR,
        "depth_dependent": False,
        "default_angle": 0.0,
        "stagger_fraction": 0.10,
    },
}

OPACITY_CASCADE_MAP = {
    OpacityRange.GHOST: {"start_delay": 0.0, "ramp_duration": 0.30},
    OpacityRange.REFERENCE: {"start_delay": 0.05, "ramp_duration": 0.25},
    OpacityRange.DIALOGUE: {"start_delay": 0.10, "ramp_duration": 0.20},
    OpacityRange.DOMINANT: {"start_delay": 0.15, "ramp_duration": 0.20},
    OpacityRange.OPAQUE: {"start_delay": 0.20, "ramp_duration": 0.15},
}

# ============================================================================
# TOOL IMPLEMENTATIONS
# ============================================================================

@mcp.tool()
def translate_domain_term(
    domain: DomainVocabulary,
    term: str
) -> Dict[str, Any]:
    """
    Translate domain-specific terminology to layer parameters.
    Zero-cost categorical mapping from expert vocabulary to technical spec.
    
    Args:
        domain: Professional domain (architect, photographer, etc.)
        term: Domain-specific term to translate
    
    Returns:
        Layer specification with opacity, blend, position, mask settings
    """
    
    domain_terms = DOMAIN_TERM_MAPPINGS.get(domain)
    
    if not domain_terms:
        return {
            "error": f"Domain '{domain}' not found",
            "available_domains": list(DOMAIN_TERM_MAPPINGS.keys())
        }
    
    if term not in domain_terms:
        return {
            "error": f"Term '{term}' not found in {domain} vocabulary",
            "available_terms": list(domain_terms.keys())
        }
    
    params = domain_terms[term]
    
    return {
        "domain": domain,
        "term": term,
        "parameters": params,
        "intentionality": f"Apply {domain} vocabulary: {term}",
        "blend_effect": BLEND_DEPTH_EFFECTS.get(params["blend"]),
        "z_index": STACK_Z_INDEX.get(params["position"]),
        "requires_true_alpha": params.get("require_true_alpha", False)
    }


@mcp.tool()
def get_compositional_pattern(
    pattern_name: str
) -> Dict[str, Any]:
    """
    Retrieve pre-validated compositional pattern.
    Returns complete layer stack with intentionality explanation.
    
    Args:
        pattern_name: Name of compositional pattern
    
    Returns:
        Complete layer stack specification with metadata
    """
    
    pattern = COMPOSITIONAL_PATTERNS.get(pattern_name)
    
    if not pattern:
        return {
            "error": f"Pattern '{pattern_name}' not found",
            "available_patterns": list(COMPOSITIONAL_PATTERNS.keys())
        }
    
    # Calculate if any layers use two-pass alpha
    uses_two_pass = any(
        layer.get("require_true_alpha", False) or 
        layer.get("mask") == MaskTreatment.TWO_PASS_ALPHA
        for layer in pattern["layers"]
    )
    
    return {
        "pattern_name": pattern_name,
        "layer_stack": pattern,
        "layer_count": len(pattern["layers"]),
        "uses_two_pass_alpha": uses_two_pass,
        "cost_multiplier": 2.0 if uses_two_pass else 1.0,
        "quality_notes": "Two-pass alpha eliminates color contamination" if uses_two_pass else None
    }


@mcp.tool()
def build_layer_stack(
    layers: List[Dict[str, Any]],
    intentionality: str,
    domain_vocabulary: DomainVocabulary,
    composition_mode: str = "custom"
) -> Dict[str, Any]:
    """
    Construct custom layer stack from component specifications.
    Performs categorical validation and intentionality checking.
    
    Args:
        layers: List of layer specifications
        intentionality: Why this stack works (cognitive/perceptual reasoning)
        domain_vocabulary: Expert vocabulary context
        composition_mode: Descriptive mode name
    
    Returns:
        Validated layer stack with warnings/recommendations
    """
    
    # Validate each layer
    validated_layers = []
    warnings = []
    
    for i, layer in enumerate(layers):
        # Check required fields
        required = ["position", "content_description", "opacity", "blend_mode", "mask_treatment"]
        missing = [f for f in required if f not in layer]
        if missing:
            return {
                "error": f"Layer {i+1} missing required fields: {missing}",
                "required_fields": required
            }
        
        # Check if blend mode would benefit from two-pass alpha
        blend_mode = BlendMode(layer["blend_mode"])
        requires_alpha = layer.get("require_true_alpha", False)
        mask_treatment = MaskTreatment(layer.get("mask_treatment"))
        
        if blend_mode in ALPHA_CRITICAL_BLENDS and not requires_alpha and mask_treatment != MaskTreatment.TWO_PASS_ALPHA:
            warnings.append(
                f"Layer {i+1}: {blend_mode.value} blend works better with two_pass_alpha "
                f"to prevent color contamination from background"
            )
        
        validated_layers.append(layer)
    
    # Calculate cost impact
    two_pass_count = sum(
        1 for layer in layers 
        if layer.get("require_true_alpha", False) or 
        layer.get("mask_treatment") == MaskTreatment.TWO_PASS_ALPHA.value
    )
    
    cost_multiplier = 1.0 + (two_pass_count * 1.0)  # Each two-pass layer doubles its own cost
    
    return {
        "layer_stack": {
            "layers": validated_layers,
            "intentionality": intentionality,
            "domain_vocabulary": domain_vocabulary,
            "composition_mode": composition_mode
        },
        "validation": {
            "valid": True,
            "warnings": warnings,
            "layer_count": len(validated_layers),
            "two_pass_layers": two_pass_count
        },
        "cost_analysis": {
            "multiplier": cost_multiplier,
            "explanation": f"{two_pass_count} layers use two-pass alpha (2x cost each)",
            "optimization_note": "Two-pass eliminates post-processing cleanup costs"
        }
    }


@mcp.tool()
def calculate_opacity_semantic(
    desired_effect: str,
    preserve_substrate: bool = True
) -> Dict[str, Any]:
    """
    Calculate opacity value from semantic intent.
    Maps perceptual goals to numeric ranges via categorical olog.
    
    Args:
        desired_effect: Semantic description (ghost, reference, dialogue, dominant, opaque)
        preserve_substrate: Whether lower layers should remain readable
    
    Returns:
        Opacity range with perceptual justification
    """
    
    # Map semantic terms to opacity ranges
    semantic_map = {
        "ghost": OpacityRange.GHOST,
        "ghost_layer": OpacityRange.GHOST,
        "subliminal": OpacityRange.GHOST,
        "reference": OpacityRange.REFERENCE,
        "reference_layer": OpacityRange.REFERENCE,
        "context": OpacityRange.REFERENCE,
        "dialogue": OpacityRange.DIALOGUE,
        "dialogue_layer": OpacityRange.DIALOGUE,
        "equal_weight": OpacityRange.DIALOGUE,
        "ambiguous": OpacityRange.DIALOGUE,
        "dominant": OpacityRange.DOMINANT,
        "dominant_layer": OpacityRange.DOMINANT,
        "primary": OpacityRange.DOMINANT,
        "opaque": OpacityRange.OPAQUE,
        "opaque_layer": OpacityRange.OPAQUE,
        "solid": OpacityRange.OPAQUE,
    }
    
    opacity_range = semantic_map.get(desired_effect.lower())
    
    if not opacity_range:
        return {
            "error": f"Unknown effect '{desired_effect}'",
            "available_effects": list(semantic_map.keys())
        }
    
    min_opacity, max_opacity = OPACITY_MAPPINGS[opacity_range]
    
    # Adjust based on substrate preservation
    if preserve_substrate and opacity_range == OpacityRange.OPAQUE:
        # Suggest dominant instead of opaque
        min_opacity, max_opacity = OPACITY_MAPPINGS[OpacityRange.DOMINANT]
        return {
            "semantic_effect": desired_effect,
            "opacity_range": OpacityRange.DOMINANT,
            "min_opacity": min_opacity,
            "max_opacity": max_opacity,
            "recommended": (min_opacity + max_opacity) / 2,
            "note": "Adjusted from opaque to dominant to preserve substrate visibility"
        }
    
    return {
        "semantic_effect": desired_effect,
        "opacity_range": opacity_range,
        "min_opacity": min_opacity,
        "max_opacity": max_opacity,
        "recommended": (min_opacity + max_opacity) / 2
    }


@mcp.tool()
def validate_layer_stack(
    layer_stack: Dict[str, Any]
) -> Dict[str, Any]:
    """
    Validate layer stack configuration for perceptual coherence.
    Checks opacity bounds, blend compatibility, z-index conflicts.
    
    Args:
        layer_stack: Complete layer stack specification
    
    Returns:
        Validation results with warnings and errors
    """
    
    warnings = []
    errors = []
    
    layers = layer_stack.get("layers", [])
    
    # Check layer count
    if len(layers) < 2:
        errors.append("Layer count must be at least 2")
    elif len(layers) > 20:
        warnings.append("Layer count exceeds 20 (practical limit for visual clarity)")
    
    # Check opacity bounds
    for i, layer in enumerate(layers):
        opacity = layer.get("opacity", 1.0)
        if opacity < 0.0 or opacity > 1.0:
            errors.append(f"Layer {i+1}: opacity {opacity} out of bounds [0.0, 1.0]")
    
    # Check z-index uniqueness (soft constraint)
    positions = [layer.get("position") for layer in layers]
    if len(positions) != len(set(positions)):
        warnings.append("Multiple layers at same stack position may cause ambiguous ordering")
    
    # Check blend mode at low opacity
    for i, layer in enumerate(layers):
        opacity = layer.get("opacity", 1.0)
        blend = layer.get("blend_mode")
        if blend == "difference" and opacity < 0.10:
            warnings.append(f"Layer {i+1}: Difference blend at {opacity:.0%} opacity is imperceptible")
    
    # Check for blend modes that benefit from two-pass alpha
    alpha_recommendations = []
    for i, layer in enumerate(layers):
        blend_str = layer.get("blend_mode", "")
        try:
            blend = BlendMode(blend_str)
            mask = layer.get("mask_treatment", "")
            requires_alpha = layer.get("require_true_alpha", False)
            
            if blend in ALPHA_CRITICAL_BLENDS:
                if not requires_alpha and mask != MaskTreatment.TWO_PASS_ALPHA.value:
                    alpha_recommendations.append({
                        "layer": i + 1,
                        "blend_mode": blend.value,
                        "recommendation": "Consider two_pass_alpha to eliminate color contamination",
                        "cost_impact": "2x inference for this layer",
                        "quality_benefit": "No halos, proper glass/shadow transparency"
                    })
        except ValueError:
            pass
    
    if alpha_recommendations:
        warnings.append(f"{len(alpha_recommendations)} layers would benefit from two-pass alpha")
    
    return {
        "valid": len(errors) == 0,
        "errors": errors,
        "warnings": warnings,
        "layer_count": len(layers),
        "alpha_recommendations": alpha_recommendations
    }


@mcp.tool()
def generate_comfyui_workflow(
    layer_stack: Dict[str, Any],
    image_width: int = 1024,
    image_height: int = 1024,
    output_mode: Literal["composite", "discrete_layers"] = "composite"
) -> Dict[str, Any]:
    """
    Generate ComfyUI workflow JSON from layer stack specification.
    Includes two-pass alpha extraction nodes when required.
    
    Args:
        layer_stack: Layer stack configuration
        image_width: Output image width
        image_height: Output image height
        output_mode: "composite" for single output, "discrete_layers" for individual layer exports
    
    Returns:
        ComfyUI workflow JSON with two-pass sequences
    """
    
    layers = layer_stack.get("layers", [])
    
    # ComfyUI workflow structure
    workflow = {
        "nodes": [],
        "connections": [],
        "metadata": {
            "intentionality": layer_stack.get("intentionality"),
            "domain_vocabulary": layer_stack.get("domain_vocabulary"),
            "composition_mode": layer_stack.get("composition_mode"),
            "uses_two_pass_alpha": False,
            "output_mode": output_mode
        }
    }
    
    node_id = 1
    layer_outputs = []  # Track output nodes for discrete layer mode
    
    # Generate nodes for each layer
    for i, layer in enumerate(layers):
        requires_alpha = layer.get("require_true_alpha", False)
        mask_treatment = layer.get("mask_treatment", "")
        
        # Check if this layer needs two-pass alpha extraction
        if requires_alpha or mask_treatment == MaskTreatment.TWO_PASS_ALPHA.value:
            workflow["metadata"]["uses_two_pass_alpha"] = True
            
            # Two-pass sequence: white background generation
            workflow["nodes"].append({
                "id": node_id,
                "type": "TextToImage",
                "title": f"Layer {i+1} - White BG",
                "inputs": {
                    "prompt": layer.get("content_description", f"layer_{i+1}") + ", on pure solid #FFFFFF white background",
                    "width": image_width,
                    "height": image_height
                }
            })
            white_bg_node = node_id
            node_id += 1
            
            # Two-pass sequence: black background generation
            workflow["nodes"].append({
                "id": node_id,
                "type": "ImageToImage",
                "title": f"Layer {i+1} - Black BG",
                "inputs": {
                    "image": white_bg_node,
                    "prompt": "Change background to pure solid #000000 black. Keep everything else exactly unchanged.",
                    "strength": 0.3  # Light editing to preserve subject
                }
            })
            black_bg_node = node_id
            node_id += 1
            
            # Two-pass alpha extraction
            workflow["nodes"].append({
                "id": node_id,
                "type": "ExtractAlphaTwoPass",
                "title": f"Layer {i+1} - Alpha Extract",
                "inputs": {
                    "white_background": white_bg_node,
                    "black_background": black_bg_node,
                },
                "notes": "Mathematical extraction: sqrt(3*255^2) ≈ 441.67 background distance"
            })
            image_node = node_id
            node_id += 1
            
        else:
            # Standard single-pass generation
            workflow["nodes"].append({
                "id": node_id,
                "type": "LoadImage",
                "title": f"Layer {i+1} - Source",
                "inputs": {
                    "image": layer.get("content_description", f"layer_{i+1}")
                }
            })
            image_node = node_id
            node_id += 1
        
        # Opacity adjustment node
        workflow["nodes"].append({
            "id": node_id,
            "type": "ImageOpacity",
            "inputs": {
                "image": image_node,
                "opacity": layer.get("opacity", 1.0)
            }
        })
        opacity_node = node_id
        node_id += 1
        
        # For discrete layer mode, save each layer individually
        if output_mode == "discrete_layers":
            workflow["nodes"].append({
                "id": node_id,
                "type": "SaveImage",
                "title": f"Layer {i+1} - Output",
                "inputs": {
                    "image": opacity_node,
                    "filename": f"layer_{i+1}_{layer.get('content_description', 'unnamed')}.png"
                }
            })
            layer_outputs.append({
                "layer_index": i + 1,
                "save_node_id": node_id,
                "content": layer.get("content_description"),
                "blend_mode": layer.get("blend_mode"),
                "opacity": layer.get("opacity"),
                "depth_index": layer.get("depth_index", i)
            })
            node_id += 1
        else:
            # Composite mode - blend into stack
            workflow["nodes"].append({
                "id": node_id,
                "type": "ImageBlend",
                "inputs": {
                    "image1": opacity_node,
                    "blend_mode": layer.get("blend_mode", "normal")
                }
            })
            blend_node = node_id
            node_id += 1
            
            # Mask node if needed (excluding two-pass alpha which is already handled)
            mask_treatment = layer.get("mask_treatment")
            if mask_treatment not in ["hard_edge", MaskTreatment.TWO_PASS_ALPHA.value]:
                feather = MASK_FEATHER_RADIUS.get(mask_treatment, 0)
                if isinstance(feather, int):
                    workflow["nodes"].append({
                        "id": node_id,
                        "type": "FeatherMask",
                        "inputs": {
                            "image": blend_node,
                            "feather_radius": feather
                        }
                    })
                    node_id += 1
    
    result = {
        "workflow": workflow,
        "layer_count": len(layers),
        "output_dimensions": [image_width, image_height],
        "node_count": len(workflow["nodes"]),
        "uses_two_pass_alpha": workflow["metadata"]["uses_two_pass_alpha"]
    }
    
    if output_mode == "discrete_layers":
        result["layer_outputs"] = layer_outputs
        result["ae_compatible"] = True
        result["import_notes"] = "Each layer saved as individual PNG with alpha. Import into AE and apply blend modes/opacity from metadata."
    
    return result


@mcp.tool()
def export_ae_project(
    layer_stack: Dict[str, Any],
    image_sources: List[str],
    comp_width: int = 1920,
    comp_height: int = 1080,
    frame_rate: float = 30.0,
    duration_seconds: float = 10.0,
    parallax_depth_multiplier: float = 1.0,
    camera_movement_pixels: int = 200,
    output_format: Literal["extendscript", "metadata_json"] = "extendscript",
    transition_spec: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    """
    Generate After Effects project from layer stack specification.
    Creates ExtendScript (.jsx) or metadata JSON for AE import with parallax animation.

    When transition_spec is provided (from compute_layer_transitions), generates
    multi-keyframe orbit-driven animation instead of linear 2-keyframe parallax.

    Args:
        layer_stack: Layer stack configuration from build_layer_stack or get_compositional_pattern
        image_sources: List of file paths to generated layer images (in layer order)
        comp_width: Composition width in pixels
        comp_height: Composition height in pixels
        frame_rate: Frames per second
        duration_seconds: Total composition duration
        parallax_depth_multiplier: Scale factor for parallax translation (1.0 = default)
        camera_movement_pixels: Total camera pan distance for parallax calculation
        output_format: "extendscript" for .jsx file, "metadata_json" for structured data
        transition_spec: Optional transition specification from compute_layer_transitions

    Returns:
        ExtendScript code or metadata JSON for After Effects project creation
    """
    
    layers = layer_stack.get("layers", [])
    
    if len(image_sources) != len(layers):
        return {
            "error": f"Mismatch: {len(layers)} layers specified but {len(image_sources)} image sources provided",
            "expected": len(layers),
            "received": len(image_sources)
        }
    
    # Build layer metadata with parallax calculations
    ae_layers = []
    for i, (layer, source) in enumerate(zip(layers, image_sources)):
        # Get depth index from layer or calculate from position
        depth_index = layer.get("depth_index")
        if depth_index is None:
            position = layer.get("position", "mid")
            if isinstance(position, StackPosition):
                position = position.value
            depth_index = STACK_Z_INDEX.get(StackPosition(position), 2)
        
        # Calculate parallax translation rate
        base_rate = PARALLAX_DEPTH_RATES.get(depth_index, 0.5)
        translation_rate = base_rate * parallax_depth_multiplier
        
        # Calculate actual pixel movement for this layer
        layer_movement = int(camera_movement_pixels * translation_rate)
        
        # Get blend mode for AE
        blend_mode = layer.get("blend_mode", "normal")
        if isinstance(blend_mode, BlendMode):
            ae_blend = AE_BLEND_MODE_MAP.get(blend_mode, "BlendingMode.NORMAL")
        else:
            try:
                ae_blend = AE_BLEND_MODE_MAP.get(BlendMode(blend_mode), "BlendingMode.NORMAL")
            except ValueError:
                ae_blend = "BlendingMode.NORMAL"
        
        ae_layers.append({
            "index": i + 1,
            "name": layer.get("content_description", f"Layer_{i+1}"),
            "source_path": source,
            "opacity": layer.get("opacity", 1.0) * 100,  # AE uses 0-100
            "blend_mode": ae_blend,
            "depth_index": depth_index,
            "translation_rate": translation_rate,
            "parallax_movement_px": layer_movement,
            "position": layer.get("position", "mid"),
            "blur_amount": _calculate_depth_blur(depth_index),
        })
    
    # Reverse layer order for AE (bottom layer first in list, but AE stacks top-down)
    ae_layers_reversed = list(reversed(ae_layers))
    
    if output_format == "metadata_json":
        result = {
            "format": "ae_metadata_json",
            "composition": {
                "name": layer_stack.get("composition_mode", "Parallax_Composition"),
                "width": comp_width,
                "height": comp_height,
                "frame_rate": frame_rate,
                "duration": duration_seconds,
                "intentionality": layer_stack.get("intentionality", "")
            },
            "layers": ae_layers,
            "parallax_settings": {
                "depth_multiplier": parallax_depth_multiplier,
                "camera_movement_px": camera_movement_pixels,
                "depth_rate_mapping": PARALLAX_DEPTH_RATES
            },
            "import_instructions": [
                "1. Import all layer images into AE project",
                "2. Create new composition with specified dimensions",
                "3. Add layers in reverse order (bottom to top)",
                "4. Apply blend modes and opacity from metadata",
                "5. Add position keyframes for parallax: start at center, end offset by parallax_movement_px",
                "6. Optional: Apply Gaussian blur based on blur_amount for depth of field"
            ]
        }
        if transition_spec is not None:
            result["transition_spec"] = transition_spec
            result["transition_enabled"] = True
        return result

    # Generate ExtendScript
    comp_name = layer_stack.get("composition_mode", "Parallax_Composition")
    intentionality = layer_stack.get("intentionality", "")

    if transition_spec is not None:
        jsx_code = _generate_ae_transition_extendscript(
            ae_layers_reversed,
            transition_spec,
            comp_name,
            comp_width,
            comp_height,
            frame_rate,
            duration_seconds,
            intentionality
        )
        transition_meta = transition_spec.get("transition_spec", transition_spec)
        return {
            "format": "extendscript",
            "file_extension": ".jsx",
            "script": jsx_code,
            "usage_instructions": [
                "1. Save the script content to a .jsx file",
                "2. Place layer images in accessible location (update paths in script if needed)",
                "3. In After Effects: File > Scripts > Run Script File",
                "4. Select the .jsx file to execute",
                f"5. Composition created with {transition_meta.get('transition_type', 'orbit')} transition"
            ],
            "layer_count": len(ae_layers),
            "transition_enabled": True,
            "transition_type": transition_meta.get("transition_type"),
            "orbit_driven": transition_meta.get("metadata", {}).get("orbit_driven", False),
            "total_frames": transition_meta.get("total_frames"),
        }

    jsx_code = _generate_ae_extendscript(
        ae_layers_reversed,
        comp_name,
        comp_width,
        comp_height,
        frame_rate,
        duration_seconds,
        camera_movement_pixels,
        intentionality
    )

    return {
        "format": "extendscript",
        "file_extension": ".jsx",
        "script": jsx_code,
        "usage_instructions": [
            "1. Save the script content to a .jsx file",
            "2. Place layer images in accessible location (update paths in script if needed)",
            "3. In After Effects: File > Scripts > Run Script File",
            "4. Select the .jsx file to execute",
            "5. Composition will be created with layers, blend modes, and parallax animation"
        ],
        "layer_count": len(ae_layers),
        "parallax_enabled": True,
        "total_camera_movement": camera_movement_pixels
    }


def _calculate_depth_blur(depth_index: int) -> float:
    """Calculate Gaussian blur amount based on depth for DoF simulation."""
    # Focal plane at depth 3 (foreground subject), blur increases with distance
    focal_depth = 3
    distance_from_focal = abs(depth_index - focal_depth)
    
    # Blur mapping: 0 at focal, increasing quadratically with distance
    blur_amounts = {
        0: 8.0,   # Very distant - significant blur
        1: 4.0,   # Background - moderate blur
        2: 1.5,   # Near midground - slight blur
        3: 0.0,   # Focal plane - sharp
        4: 2.0,   # Near foreground - slight blur (less than background)
    }
    return blur_amounts.get(depth_index, distance_from_focal * 2.0)


def _generate_ae_extendscript(
    layers: List[Dict[str, Any]],
    comp_name: str,
    width: int,
    height: int,
    fps: float,
    duration: float,
    camera_movement: int,
    intentionality: str
) -> str:
    """Generate After Effects ExtendScript code for layer stack with parallax."""
    
    script_lines = [
        "// Auto-generated ExtendScript from Layering Visual Vocabulary MCP",
        f"// Composition: {comp_name}",
        f"// Intentionality: {intentionality}",
        "// Generated with parallax depth animation",
        "",
        "// Create new composition",
        f'var comp = app.project.items.addComp("{comp_name}", {width}, {height}, 1, {duration}, {fps});',
        "",
        "// Import footage items",
        "var footageItems = [];",
    ]
    
    # Import footage
    for i, layer in enumerate(layers):
        source_path = layer['source_path'].replace('\\', '\\\\')  # Escape backslashes
        script_lines.append(f'var file{i} = new File("{source_path}");')
        script_lines.append(f'if (file{i}.exists) {{')
        script_lines.append(f'    footageItems[{i}] = app.project.importFile(new ImportOptions(file{i}));')
        script_lines.append(f'}} else {{')
        script_lines.append(f'    alert("File not found: {source_path}");')
        script_lines.append(f'}}')
        script_lines.append("")
    
    # Add layers to composition
    script_lines.append("// Add layers to composition")
    for i, layer in enumerate(layers):
        layer_name = layer['name'].replace('"', '\\"')
        script_lines.extend([
            f'if (footageItems[{i}]) {{',
            f'    var layer{i} = comp.layers.add(footageItems[{i}]);',
            f'    layer{i}.name = "{layer_name}";',
            f'    layer{i}.opacity.setValue({layer["opacity"]});',
            f'    layer{i}.blendingMode = {layer["blend_mode"]};',
            "",
            f'    // Parallax animation - depth index: {layer["depth_index"]}, rate: {layer["translation_rate"]:.2f}',
            f'    var startPos = layer{i}.position.value;',
            f'    var endOffset = {layer["parallax_movement_px"]};',
            f'    layer{i}.position.setValueAtTime(0, startPos);',
            f'    layer{i}.position.setValueAtTime({duration}, [startPos[0] + endOffset, startPos[1]]);',
            "",
        ])
        
        # Add blur effect for depth of field if blur > 0
        if layer.get("blur_amount", 0) > 0:
            script_lines.extend([
                f'    // Depth of field blur: {layer["blur_amount"]:.1f}px',
                f'    var blur{i} = layer{i}.Effects.addProperty("ADBE Gaussian Blur 2");',
                f'    blur{i}.property("Blurriness").setValue({layer["blur_amount"]});',
            ])
        
        script_lines.append("}")
        script_lines.append("")
    
    # Final touches
    script_lines.extend([
        "// Open composition",
        "comp.openInViewer();",
        "",
        f'alert("Composition \\"{comp_name}\\" created with " + comp.numLayers + " layers and parallax animation.");',
    ])
    
    return "\n".join(script_lines)


@mcp.tool()
def get_parallax_depth_mapping() -> Dict[str, Any]:
    """
    Get the parallax translation rate mapping for depth indices.
    Shows how layer depth translates to camera-relative movement.
    
    Returns:
        Depth index to translation rate mapping with explanations
    """
    return {
        "depth_rate_mapping": PARALLAX_DEPTH_RATES,
        "explanation": {
            "concept": "Parallax creates depth illusion through differential translation rates",
            "camera_relative": "Rates are multipliers of camera movement",
            "depth_0_atmospheric": "0.15x - Distant elements move very slowly (sky, far mountains)",
            "depth_1_background": "0.35x - Background elements move slowly",
            "depth_2_midground": "0.60x - Midground elements at moderate rate",
            "depth_3_foreground": "0.85x - Foreground subject near camera rate",
            "depth_4_near": "1.20x - Near foreground moves faster than camera (overcranking effect)",
        },
        "usage": {
            "camera_pan_right": "Distant layers shift left slowly, near layers shift left quickly",
            "camera_pan_up": "Distant layers shift down slowly, near layers shift down quickly",
            "depth_multiplier": "Scale all rates uniformly to intensify or soften parallax effect"
        },
        "ae_integration": "export_ae_project uses these rates to generate position keyframes"
    }


@mcp.tool()
def get_two_pass_alpha_guidance(
    blend_mode: BlendMode,
    subject_type: str = "general"
) -> Dict[str, Any]:
    """
    Get guidance on when to use two-pass alpha extraction.
    Explains cost/quality tradeoffs and use cases.
    
    Args:
        blend_mode: The blend mode being used
        subject_type: Type of subject (portrait, product, glass, shadow, etc.)
    
    Returns:
        Recommendation with cost analysis and quality benefits
    """
    
    # Subjects that particularly benefit from true alpha
    alpha_critical_subjects = {
        "glass", "transparent", "translucent", "shadow", "reflection",
        "hair", "fur", "fine_detail", "smoke", "fog", "water"
    }
    
    benefits_from_alpha = blend_mode in ALPHA_CRITICAL_BLENDS
    subject_needs_alpha = any(keyword in subject_type.lower() for keyword in alpha_critical_subjects)
    
    recommendation = {
        "blend_mode": blend_mode.value,
        "subject_type": subject_type,
        "recommend_two_pass": benefits_from_alpha or subject_needs_alpha,
        "reasoning": []
    }
    
    if blend_mode in ALPHA_CRITICAL_BLENDS:
        recommendation["reasoning"].append({
            "factor": "blend_mode_sensitivity",
            "explanation": f"{blend_mode.value} blend interacts with background color, causing contamination with simple opacity",
            "without_alpha": "White or black halos, color shift, inaccurate composite",
            "with_alpha": "Clean edge integration, proper color mixing"
        })
    
    if subject_needs_alpha:
        recommendation["reasoning"].append({
            "factor": "subject_complexity",
            "explanation": f"{subject_type} contains semi-transparent or fine-detail elements",
            "without_alpha": "Lost detail, hard edges on soft subjects",
            "with_alpha": "Preserves glass transparency, shadow softness, hair detail"
        })
    
    recommendation["cost_analysis"] = {
        "inference_cost": "2x (generates white BG + black BG)",
        "post_processing": "0 (eliminates manual cleanup)",
        "total_cost_vs_cleanup": "Often cheaper when factoring cleanup time",
        "quality_improvement": "Dramatic for multiply/screen blends and transparent subjects"
    }
    
    recommendation["technique_details"] = {
        "mathematical_basis": "If same pixel on pure black and pure white, alpha = f(color_difference)",
        "background_distance": "sqrt(3 * 255^2) ≈ 441.67 in RGB space",
        "generation_approach": "Use image editing to change BG color while preserving subject",
        "key_advantage": "No color keying artifacts, handles semi-transparency correctly"
    }
    
    return recommendation


@mcp.tool()
def get_intentionality_explanation(
    opacity: Optional[float] = None,
    blend_mode: Optional[BlendMode] = None,
    mask_treatment: Optional[MaskTreatment] = None
) -> Dict[str, Any]:
    """
    Get intentionality explanations for layer parameters.
    Explains WHY specific choices work based on Layer 2 principles.
    
    Args:
        opacity: Opacity value to explain
        blend_mode: Blend mode to explain
        mask_treatment: Mask treatment to explain
    
    Returns:
        Intentionality explanations with perceptual/cognitive reasoning
    """
    
    explanations = {}
    
    if opacity is not None:
        # Determine opacity range
        if 0.05 <= opacity <= 0.15:
            explanations["opacity"] = {
                "range": "ghost_layer",
                "perceptual_mechanism": "Below threshold of sustained attention",
                "why_it_works": "Creates subliminal context without cognitive load",
                "use_when": "Subtle watermarks, atmospheric depth, background texture"
            }
        elif 0.25 <= opacity <= 0.40:
            explanations["opacity"] = {
                "range": "reference_layer",
                "perceptual_mechanism": "Present but hierarchically subordinate",
                "why_it_works": "Sufficient to read, insufficient to dominate",
                "use_when": "Construction guides, site context, supporting information"
            }
        elif 0.50 <= opacity <= 0.60:
            explanations["opacity"] = {
                "range": "dialogue_layer",
                "perceptual_mechanism": "Equal visual weight creates perceptual oscillation",
                "why_it_works": "Ambiguous hierarchy forces active engagement",
                "use_when": "Double exposure, comparative analysis, temporal blend"
            }
        elif 0.70 <= opacity <= 0.85:
            explanations["opacity"] = {
                "range": "dominant_layer",
                "perceptual_mechanism": "Clear hierarchy while maintaining substrate visibility",
                "why_it_works": "Primary reading with contextual awareness",
                "use_when": "Key information, primary subject matter"
            }
        else:
            explanations["opacity"] = {
                "range": "opaque_layer",
                "perceptual_mechanism": "Complete occlusion of substrate",
                "why_it_works": "Mimics physical world object occlusion",
                "use_when": "Base imagery, solid backgrounds, definitive overlays"
            }
    
    if blend_mode is not None:
        blend_explanations = {
            BlendMode.MULTIPLY: {
                "physics": "light_absorption",
                "spatial_effect": "recedes_spatially",
                "why_it_works": "Darkening mimics shadow and atmospheric perspective",
                "use_when": "Create depth, shadows, aged patina",
                "alpha_sensitivity": "HIGH - background color affects result significantly"
            },
            BlendMode.SCREEN: {
                "physics": "light_emission",
                "spatial_effect": "advances_spatially",
                "why_it_works": "Lightening mimics glow and proximity",
                "use_when": "Highlights, atmospheric light, ethereal effects",
                "alpha_sensitivity": "HIGH - background color affects result significantly"
            },
            BlendMode.OVERLAY: {
                "physics": "surface_quality",
                "spatial_effect": "maintains_plane",
                "why_it_works": "Preserves value structure while adding variation",
                "use_when": "Paper texture, material quality, grain",
                "alpha_sensitivity": "MEDIUM - some background interaction"
            },
            BlendMode.NORMAL: {
                "physics": "simple_occlusion",
                "spatial_effect": "clear_hierarchy",
                "why_it_works": "Straightforward layering matches physical stacking",
                "use_when": "Direct replacement, clean cutouts",
                "alpha_sensitivity": "LOW - opacity-only control"
            },
        }
        explanations["blend_mode"] = blend_explanations.get(blend_mode, {})
    
    if mask_treatment is not None:
        mask_explanations = {
            MaskTreatment.HARD_EDGE: {
                "perceptual_quality": "discrete_boundary",
                "why_it_works": "Sharp transitions match physical object edges",
                "use_when": "Geometric forms, technical precision, clean cutouts"
            },
            MaskTreatment.SOFT_FEATHER: {
                "perceptual_quality": "organic_blend",
                "why_it_works": "Gradual transitions match natural focus falloff",
                "use_when": "Photographic compositing, atmospheric integration"
            },
            MaskTreatment.GRADIENT_REVEAL: {
                "perceptual_quality": "spatial_progression",
                "why_it_works": "Directional fade suggests narrative transition",
                "use_when": "Time passage, depth fog, focus falloff"
            },
            MaskTreatment.TWO_PASS_ALPHA: {
                "perceptual_quality": "true_transparency",
                "why_it_works": "Mathematical extraction preserves semi-transparency and prevents color contamination",
                "use_when": "Glass, shadows, complex edges, multiply/screen blends",
                "technique": "Generate on white + black backgrounds, solve for alpha mathematically",
                "cost_impact": "2x inference, eliminates cleanup",
                "quality_benefit": "No halos, proper glass/shadow transparency"
            },
        }
        explanations["mask_treatment"] = mask_explanations.get(mask_treatment, {})
    
    return explanations


# ============================================================================
# TRANSITION HELPERS (deterministic, zero LLM cost)
# ============================================================================

def _compute_easing(t: float, easing_type: EasingFunction) -> float:
    """Pure easing: maps linear t [0,1] to eased t [0,1]."""
    t = max(0.0, min(1.0, t))
    if easing_type == EasingFunction.LINEAR or easing_type == EasingFunction.ORBIT_DRIVEN:
        return t
    elif easing_type == EasingFunction.EASE_IN:
        return t * t
    elif easing_type == EasingFunction.EASE_OUT:
        return 1.0 - (1.0 - t) * (1.0 - t)
    elif easing_type == EasingFunction.EASE_IN_OUT:
        if t < 0.5:
            return 4.0 * t * t * t
        else:
            return 1.0 - pow(-2.0 * t + 2.0, 3) / 2.0
    return t


def _sample_orbit_for_frame(
    orbit_trajectory: List[Dict[str, Any]],
    frame_idx: int,
    total_frames: int
) -> Dict[str, Any]:
    """
    Sample orbit trajectory at a given frame position.
    Linear interpolation between bracketing trajectory states.
    Port of interpolatePortraitAtPhase from layerFxEngine.js.
    """
    if not orbit_trajectory or total_frames <= 1:
        return {}

    t = frame_idx / max(1, total_frames - 1)
    traj_pos = t * (len(orbit_trajectory) - 1)
    lower_idx = int(traj_pos)
    upper_idx = min(lower_idx + 1, len(orbit_trajectory) - 1)
    alpha = traj_pos - lower_idx

    if lower_idx == upper_idx:
        return dict(orbit_trajectory[lower_idx])

    lower = orbit_trajectory[lower_idx]
    upper = orbit_trajectory[upper_idx]

    result = {}
    all_keys = set(list(lower.keys()) + list(upper.keys()))
    for key in all_keys:
        v_low = lower.get(key, 0)
        v_high = upper.get(key, 0)
        if isinstance(v_low, (int, float)) and isinstance(v_high, (int, float)):
            result[key] = v_low + alpha * (v_high - v_low)
        else:
            result[key] = v_low if alpha < 0.5 else v_high

    return result


def _build_ae_layer_metadata(
    layers: List[Dict[str, Any]],
    parallax_depth_multiplier: float,
    camera_movement_pixels: int
) -> List[Dict[str, Any]]:
    """
    Build per-layer metadata from a layer stack.
    Reuses depth/parallax logic from export_ae_project.
    """
    ae_layers = []
    for i, layer in enumerate(layers):
        depth_index = layer.get("depth_index")
        if depth_index is None:
            position = layer.get("position", "mid")
            if isinstance(position, StackPosition):
                position = position.value
            try:
                depth_index = STACK_Z_INDEX.get(StackPosition(position), 2)
            except ValueError:
                depth_index = 2

        base_rate = PARALLAX_DEPTH_RATES.get(depth_index, 0.5)
        translation_rate = base_rate * parallax_depth_multiplier
        layer_movement = int(camera_movement_pixels * translation_rate)

        blend_mode_str = layer.get("blend_mode", "normal")
        if isinstance(blend_mode_str, BlendMode):
            blend_mode_str = blend_mode_str.value

        ae_layers.append({
            "index": i,
            "name": layer.get("content_description", layer.get("content", f"Layer_{i}")),
            "depth_index": depth_index,
            "translation_rate": translation_rate,
            "parallax_movement_px": layer_movement,
            "base_opacity": layer.get("opacity", 1.0),
            "blend_mode": blend_mode_str,
            "blur_amount": _calculate_depth_blur(depth_index),
            "position": layer.get("position", "mid"),
        })
    return ae_layers


def _compute_parallax_push_frame(
    ae_layers: List[Dict[str, Any]],
    eased_t: float,
    camera_movement: int,
    orbit_state: Optional[Dict[str, Any]] = None
) -> List[Dict[str, Any]]:
    """Depth-rate-scaled translate_x per layer."""
    transforms = []
    # Orbit dominance can modulate speed
    speed_mod = 1.0
    if orbit_state:
        # Use mean activity as speed modulator
        numeric_vals = [v for v in orbit_state.values() if isinstance(v, (int, float))]
        if numeric_vals:
            mean_activity = sum(abs(v - 0.5) for v in numeric_vals) / len(numeric_vals)
            speed_mod = 0.7 + 0.6 * mean_activity  # 0.7..1.3

    for layer in ae_layers:
        translate_x = eased_t * layer["parallax_movement_px"] * speed_mod
        transforms.append({
            "layer_index": layer["index"],
            "translate_x": round(translate_x, 2),
            "translate_y": 0.0,
            "scale": 1.0,
            "rotation_degrees": 0.0,
            "opacity": layer["base_opacity"],
            "blend_mode": layer["blend_mode"],
            "mask_angle_degrees": 0.0,
            "mask_progress": 0.0,
            "blur_amount": layer["blur_amount"],
            "z_depth": float(layer["depth_index"]),
        })
    return transforms


def _compute_depth_peel_frame(
    ae_layers: List[Dict[str, Any]],
    eased_t: float,
    stagger_fraction: float = 0.15,
    max_scale_offset: float = 0.15,
    orbit_state: Optional[Dict[str, Any]] = None
) -> List[Dict[str, Any]]:
    """Layers peel off sequentially, foreground first."""
    transforms = []
    n = len(ae_layers)
    if n == 0:
        return transforms

    # Sort by depth_index descending (foreground first)
    sorted_layers = sorted(ae_layers, key=lambda l: l["depth_index"], reverse=True)
    max_depth = max(l["depth_index"] for l in ae_layers)

    for rank, layer in enumerate(sorted_layers):
        # Each layer's peel starts at a staggered time
        peel_start = rank * stagger_fraction
        peel_end = peel_start + (1.0 - n * stagger_fraction)
        peel_end = max(peel_end, peel_start + 0.1)

        if eased_t < peel_start:
            local_t = 0.0
        elif eased_t > peel_end:
            local_t = 1.0
        else:
            local_t = (eased_t - peel_start) / (peel_end - peel_start)

        # Scale increases (zooming away), opacity decreases
        scale = 1.0 + local_t * max_scale_offset
        opacity = layer["base_opacity"] * (1.0 - local_t * 0.8)
        z_depth = float(layer["depth_index"]) + local_t * 2.0

        transforms.append({
            "layer_index": layer["index"],
            "translate_x": local_t * 20.0 * (layer["depth_index"] / max(1, max_depth)),
            "translate_y": 0.0,
            "scale": round(scale, 4),
            "rotation_degrees": 0.0,
            "opacity": round(max(0.0, min(1.0, opacity)), 4),
            "blend_mode": layer["blend_mode"],
            "mask_angle_degrees": 0.0,
            "mask_progress": 0.0,
            "blur_amount": layer["blur_amount"] + local_t * 3.0,
            "z_depth": round(z_depth, 3),
        })

    # Re-sort by original index
    transforms.sort(key=lambda t: t["layer_index"])
    return transforms


def _compute_iris_reveal_frame(
    ae_layers: List[Dict[str, Any]],
    eased_t: float,
    stagger_fraction: float = 0.15,
    orbit_state: Optional[Dict[str, Any]] = None
) -> List[Dict[str, Any]]:
    """Circular mask expanding from center, back-to-front reveal."""
    transforms = []
    n = len(ae_layers)

    # Sort by depth_index ascending (background reveals first)
    sorted_layers = sorted(ae_layers, key=lambda l: l["depth_index"])

    for rank, layer in enumerate(sorted_layers):
        reveal_start = rank * stagger_fraction
        reveal_end = reveal_start + (1.0 - n * stagger_fraction)
        reveal_end = max(reveal_end, reveal_start + 0.1)

        if eased_t < reveal_start:
            progress = 1.0  # fully masked
        elif eased_t > reveal_end:
            progress = 0.0  # fully revealed
        else:
            progress = 1.0 - (eased_t - reveal_start) / (reveal_end - reveal_start)

        transforms.append({
            "layer_index": layer["index"],
            "translate_x": 0.0,
            "translate_y": 0.0,
            "scale": 1.0,
            "rotation_degrees": 0.0,
            "opacity": layer["base_opacity"],
            "blend_mode": layer["blend_mode"],
            "mask_angle_degrees": 360.0,  # radial
            "mask_progress": round(max(0.0, min(1.0, progress)), 4),
            "blur_amount": layer["blur_amount"],
            "z_depth": float(layer["depth_index"]),
        })

    transforms.sort(key=lambda t: t["layer_index"])
    return transforms


def _compute_blend_breathe_frame(
    ae_layers: List[Dict[str, Any]],
    eased_t: float,
    breathe_cycles: int = 2,
    orbit_state: Optional[Dict[str, Any]] = None
) -> List[Dict[str, Any]]:
    """Sinusoidal opacity oscillation. Orbit tension modulates amplitude."""
    transforms = []
    amplitude = 0.25
    if orbit_state:
        numeric_vals = [v for v in orbit_state.values() if isinstance(v, (int, float))]
        if numeric_vals:
            spread = max(numeric_vals) - min(numeric_vals) if len(numeric_vals) > 1 else 0.0
            amplitude = 0.15 + 0.35 * spread

    for layer in ae_layers:
        # Phase offset per layer for visual interest
        phase_offset = layer["depth_index"] * 0.3
        wave = math.sin(2.0 * math.pi * breathe_cycles * eased_t + phase_offset)

        opacity = layer["base_opacity"] + wave * amplitude
        opacity = max(0.05, min(1.0, opacity))

        # Blend mode hint: oscillate between base and complementary
        blend = layer["blend_mode"]

        transforms.append({
            "layer_index": layer["index"],
            "translate_x": 0.0,
            "translate_y": 0.0,
            "scale": 1.0 + wave * 0.02,  # subtle scale pulse
            "rotation_degrees": 0.0,
            "opacity": round(opacity, 4),
            "blend_mode": blend,
            "mask_angle_degrees": 0.0,
            "mask_progress": 0.0,
            "blur_amount": layer["blur_amount"],
            "z_depth": float(layer["depth_index"]),
        })
    return transforms


def _compute_opacity_cascade_frame(
    ae_layers: List[Dict[str, Any]],
    eased_t: float,
    stagger_fraction: float = 0.20,
    cascade_direction: str = "front_to_back",
    orbit_state: Optional[Dict[str, Any]] = None
) -> List[Dict[str, Any]]:
    """Sequential opacity ramp per layer with stagger."""
    transforms = []
    n = len(ae_layers)

    # Sort by depth
    if cascade_direction == "front_to_back":
        sorted_layers = sorted(ae_layers, key=lambda l: l["depth_index"], reverse=True)
    else:
        sorted_layers = sorted(ae_layers, key=lambda l: l["depth_index"])

    for rank, layer in enumerate(sorted_layers):
        cascade_start = rank * stagger_fraction
        cascade_end = cascade_start + (1.0 - n * stagger_fraction)
        cascade_end = max(cascade_end, cascade_start + 0.1)

        if eased_t < cascade_start:
            local_t = 0.0
        elif eased_t > cascade_end:
            local_t = 1.0
        else:
            local_t = (eased_t - cascade_start) / (cascade_end - cascade_start)

        # Orbit can modulate target opacity
        target_opacity = layer["base_opacity"]
        if orbit_state:
            numeric_vals = [v for v in orbit_state.values() if isinstance(v, (int, float))]
            if numeric_vals:
                mean_val = sum(numeric_vals) / len(numeric_vals)
                target_opacity = layer["base_opacity"] * (0.5 + 0.5 * mean_val)

        opacity = local_t * target_opacity

        transforms.append({
            "layer_index": layer["index"],
            "translate_x": 0.0,
            "translate_y": 0.0,
            "scale": 1.0,
            "rotation_degrees": 0.0,
            "opacity": round(max(0.0, min(1.0, opacity)), 4),
            "blend_mode": layer["blend_mode"],
            "mask_angle_degrees": 0.0,
            "mask_progress": 0.0,
            "blur_amount": layer["blur_amount"],
            "z_depth": float(layer["depth_index"]),
        })

    transforms.sort(key=lambda t: t["layer_index"])
    return transforms


def _compute_mask_wipe_frame(
    ae_layers: List[Dict[str, Any]],
    eased_t: float,
    default_angle: float = 0.0,
    stagger_fraction: float = 0.10,
    orbit_state: Optional[Dict[str, Any]] = None,
    prev_orbit_state: Optional[Dict[str, Any]] = None
) -> List[Dict[str, Any]]:
    """Directional linear wipe. Orbit flow vector drives angle."""
    transforms = []
    n = len(ae_layers)

    # Compute wipe angle from orbit flow vector
    wipe_angle = default_angle
    if orbit_state and prev_orbit_state:
        numeric_keys = [k for k in orbit_state if isinstance(orbit_state.get(k), (int, float))
                        and isinstance(prev_orbit_state.get(k), (int, float))]
        if len(numeric_keys) >= 2:
            dx = orbit_state[numeric_keys[0]] - prev_orbit_state[numeric_keys[0]]
            dy = orbit_state[numeric_keys[1]] - prev_orbit_state[numeric_keys[1]]
            if abs(dx) > 1e-6 or abs(dy) > 1e-6:
                wipe_angle = math.degrees(math.atan2(dy, dx))

    for rank, layer in enumerate(ae_layers):
        wipe_start = rank * stagger_fraction
        wipe_end = wipe_start + (1.0 - n * stagger_fraction)
        wipe_end = max(wipe_end, wipe_start + 0.1)

        if eased_t < wipe_start:
            progress = 0.0
        elif eased_t > wipe_end:
            progress = 1.0
        else:
            progress = (eased_t - wipe_start) / (wipe_end - wipe_start)

        transforms.append({
            "layer_index": layer["index"],
            "translate_x": 0.0,
            "translate_y": 0.0,
            "scale": 1.0,
            "rotation_degrees": 0.0,
            "opacity": layer["base_opacity"],
            "blend_mode": layer["blend_mode"],
            "mask_angle_degrees": round(wipe_angle, 2),
            "mask_progress": round(max(0.0, min(1.0, progress)), 4),
            "blur_amount": layer["blur_amount"],
            "z_depth": float(layer["depth_index"]),
        })
    return transforms


# ============================================================================
# TRANSITION TOOLS
# ============================================================================

@mcp.tool()
def get_transition_patterns() -> Dict[str, Any]:
    """
    List available transition types with descriptions and configurations.
    Returns all transition patterns with their properties and defaults.
    """
    patterns = {}
    for tt, config in TRANSITION_PATTERNS_CONFIG.items():
        patterns[tt.value] = {
            "description": config["description"],
            "primary_property": config["primary_property"],
            "default_easing": config["default_easing"].value,
            "depth_dependent": config["depth_dependent"],
            "orbit_compatible": True,
        }
    return {
        "transition_patterns": patterns,
        "easing_functions": [e.value for e in EasingFunction],
        "usage": "Pass transition_type to compute_layer_transitions along with a layer_stack"
    }


@mcp.tool()
def compute_layer_transitions(
    layer_stack: Dict[str, Any],
    transition_type: TransitionType,
    duration_seconds: float = 5.0,
    fps: float = 30.0,
    camera_movement_pixels: int = 200,
    parallax_depth_multiplier: float = 1.0,
    easing: EasingFunction = EasingFunction.EASE_IN_OUT,
    orbit_trajectory: Optional[List[Dict[str, Any]]] = None,
    orbit_phase_portrait: Optional[List[Dict[str, Any]]] = None,
    transition_direction: Literal["forward", "reverse"] = "forward",
) -> Dict[str, Any]:
    """
    Compute per-frame per-layer transforms for a transition animation.
    Entirely deterministic — Layer 2 computation, zero LLM cost.

    Works in two modes:
    - Without orbit data: uses built-in easing and PARALLAX_DEPTH_RATES
    - With orbit data: samples orbit trajectory to modulate timing, direction, intensity

    Args:
        layer_stack: Layer stack from build_layer_stack or get_compositional_pattern
        transition_type: Type of transition animation
        duration_seconds: Total transition duration
        fps: Frames per second
        camera_movement_pixels: Total camera pan distance (for parallax_push)
        parallax_depth_multiplier: Scale factor for parallax translation rates
        easing: Easing curve type (orbit_driven requires orbit_trajectory)
        orbit_trajectory: Optional list of orbit state dicts from integrate_trajectory
        orbit_phase_portrait: Optional phase portrait from extractPhasePortrait
        transition_direction: "forward" or "reverse"

    Returns:
        TransitionSpec with per-frame per-layer transforms
    """
    layers = layer_stack.get("layers", layer_stack.get("layer_stack", {}).get("layers", []))
    if not layers:
        return {"error": "No layers found in layer_stack"}

    total_frames = max(2, int(duration_seconds * fps))

    # Build per-layer metadata
    ae_layers = _build_ae_layer_metadata(layers, parallax_depth_multiplier, camera_movement_pixels)

    # Resolve easing fallback
    resolved_easing = easing
    if easing == EasingFunction.ORBIT_DRIVEN and not orbit_trajectory:
        pattern_config = TRANSITION_PATTERNS_CONFIG.get(transition_type, {})
        resolved_easing = pattern_config.get("default_easing", EasingFunction.EASE_IN_OUT)

    # Get pattern config
    pattern_config = TRANSITION_PATTERNS_CONFIG.get(transition_type, {})

    # Build frames
    frames = []
    for frame_idx in range(total_frames):
        raw_t = frame_idx / max(1, total_frames - 1)
        if transition_direction == "reverse":
            raw_t = 1.0 - raw_t
        eased_t = _compute_easing(raw_t, resolved_easing)
        time_seconds = round(frame_idx / fps, 4)

        # Sample orbit if available
        orbit_state = None
        prev_orbit_state = None
        phase_pct = raw_t * 100.0
        if orbit_trajectory:
            orbit_state = _sample_orbit_for_frame(orbit_trajectory, frame_idx, total_frames)
            if easing == EasingFunction.ORBIT_DRIVEN and orbit_state:
                # Use orbit position to modulate eased_t
                numeric_vals = [v for v in orbit_state.values() if isinstance(v, (int, float))]
                if numeric_vals:
                    orbit_mean = sum(numeric_vals) / len(numeric_vals)
                    eased_t = max(0.0, min(1.0, orbit_mean))
            if frame_idx > 0:
                prev_orbit_state = _sample_orbit_for_frame(orbit_trajectory, frame_idx - 1, total_frames)
        if orbit_phase_portrait:
            # Interpolate phase_pct from portrait
            n_phases = len(orbit_phase_portrait)
            if n_phases > 0:
                portrait_idx = raw_t * (n_phases - 1)
                lower = int(portrait_idx)
                upper = min(lower + 1, n_phases - 1)
                alpha = portrait_idx - lower
                phase_low = orbit_phase_portrait[lower].get("phasePct", 0)
                phase_high = orbit_phase_portrait[upper].get("phasePct", 0)
                phase_pct = phase_low + alpha * (phase_high - phase_low)

        # Compute transforms based on transition type
        if transition_type == TransitionType.PARALLAX_PUSH:
            layer_transforms = _compute_parallax_push_frame(
                ae_layers, eased_t, camera_movement_pixels, orbit_state
            )
        elif transition_type == TransitionType.DEPTH_PEEL:
            layer_transforms = _compute_depth_peel_frame(
                ae_layers, eased_t,
                stagger_fraction=pattern_config.get("stagger_fraction", 0.15),
                max_scale_offset=pattern_config.get("max_scale_offset", 0.15),
                orbit_state=orbit_state
            )
        elif transition_type == TransitionType.IRIS_REVEAL:
            layer_transforms = _compute_iris_reveal_frame(
                ae_layers, eased_t,
                stagger_fraction=pattern_config.get("stagger_fraction", 0.15),
                orbit_state=orbit_state
            )
        elif transition_type == TransitionType.BLEND_BREATHE:
            layer_transforms = _compute_blend_breathe_frame(
                ae_layers, eased_t,
                breathe_cycles=pattern_config.get("breathe_cycles", 2),
                orbit_state=orbit_state
            )
        elif transition_type == TransitionType.OPACITY_CASCADE:
            layer_transforms = _compute_opacity_cascade_frame(
                ae_layers, eased_t,
                stagger_fraction=pattern_config.get("stagger_fraction", 0.20),
                cascade_direction=pattern_config.get("cascade_direction", "front_to_back"),
                orbit_state=orbit_state
            )
        elif transition_type == TransitionType.MASK_WIPE:
            layer_transforms = _compute_mask_wipe_frame(
                ae_layers, eased_t,
                default_angle=pattern_config.get("default_angle", 0.0),
                stagger_fraction=pattern_config.get("stagger_fraction", 0.10),
                orbit_state=orbit_state,
                prev_orbit_state=prev_orbit_state
            )
        else:
            layer_transforms = _compute_parallax_push_frame(
                ae_layers, eased_t, camera_movement_pixels, orbit_state
            )

        frames.append({
            "frame_index": frame_idx,
            "time_seconds": time_seconds,
            "phase_pct": round(phase_pct, 2),
            "layer_transforms": layer_transforms,
        })

    return {
        "transition_spec": {
            "transition_type": transition_type.value,
            "duration_seconds": duration_seconds,
            "fps": fps,
            "total_frames": total_frames,
            "easing": resolved_easing.value,
            "frames": frames,
            "metadata": {
                "orbit_driven": orbit_trajectory is not None,
                "parallax_rates_used": dict(PARALLAX_DEPTH_RATES),
                "camera_movement_pixels": camera_movement_pixels,
                "layer_count": len(ae_layers),
                "transition_direction": transition_direction,
            }
        },
        "summary": {
            "total_frames": total_frames,
            "total_keyframe_values": total_frames * len(ae_layers) * 11,
            "transition_type": transition_type.value,
            "orbit_driven": orbit_trajectory is not None,
            "layer_count": len(ae_layers),
        }
    }


# ============================================================================
# TRANSITION AE EXPORT HELPER
# ============================================================================

def _generate_ae_transition_extendscript(
    layers: List[Dict[str, Any]],
    transition_spec: Dict[str, Any],
    comp_name: str,
    width: int,
    height: int,
    fps: float,
    duration: float,
    intentionality: str
) -> str:
    """Generate After Effects ExtendScript with orbit-driven multi-keyframe animation."""

    spec = transition_spec.get("transition_spec", transition_spec)
    frames = spec.get("frames", [])
    total_frames = spec.get("total_frames", len(frames))

    # Sample every Nth frame to avoid excessive keyframes (AE handles interpolation)
    keyframe_interval = max(1, total_frames // 50)  # ~50 keyframes max

    script_lines = [
        "// Auto-generated ExtendScript from Layering Visual Vocabulary MCP",
        f"// Composition: {comp_name}",
        f"// Intentionality: {intentionality}",
        f"// Transition: {spec.get('transition_type', 'unknown')} ({spec.get('easing', 'unknown')} easing)",
        f"// Orbit-driven: {spec.get('metadata', {}).get('orbit_driven', False)}",
        f"// Total frames: {total_frames}, keyframe interval: {keyframe_interval}",
        "",
        "// Create composition",
        f'var comp = app.project.items.addComp("{comp_name}", {width}, {height}, 1, {duration}, {fps});',
        "",
        "// Import footage",
        "var footageItems = [];",
    ]

    # Import footage
    for i, layer in enumerate(layers):
        source_path = layer['source_path'].replace('\\', '\\\\')
        script_lines.extend([
            f'var file{i} = new File("{source_path}");',
            f'if (file{i}.exists) {{',
            f'    footageItems[{i}] = app.project.importFile(new ImportOptions(file{i}));',
            f'}} else {{',
            f'    alert("File not found: {source_path}");',
            f'}}',
            "",
        ])

    # Add layers and keyframes
    script_lines.append("// Add layers with transition keyframes")
    for i, layer in enumerate(layers):
        layer_name = layer.get('name', f'Layer_{i}').replace('"', '\\"')
        blend_mode = layer.get('blend_mode', 'BlendingMode.NORMAL')

        script_lines.extend([
            f'if (footageItems[{i}]) {{',
            f'    var layer{i} = comp.layers.add(footageItems[{i}]);',
            f'    layer{i}.name = "{layer_name}";',
            f'    layer{i}.blendingMode = {blend_mode};',
            "",
        ])

        # Collect keyframes for this layer from transition frames
        script_lines.append(f'    // Transition keyframes for {layer_name}')

        for frame in frames:
            if frame["frame_index"] % keyframe_interval != 0 and frame["frame_index"] != total_frames - 1:
                continue

            t = frame["time_seconds"]
            # Find this layer's transform in the frame
            lt = None
            for transform in frame.get("layer_transforms", []):
                if transform.get("layer_index") == i:
                    lt = transform
                    break

            if lt is None:
                continue

            tx = lt.get("translate_x", 0.0)
            ty = lt.get("translate_y", 0.0)
            opacity = lt.get("opacity", 1.0) * 100.0
            scale_val = lt.get("scale", 1.0) * 100.0
            rotation = lt.get("rotation_degrees", 0.0)
            blur = lt.get("blur_amount", 0.0)

            # Position keyframe
            script_lines.append(
                f'    layer{i}.position.setValueAtTime({t}, '
                f'[{width/2} + {tx:.1f}, {height/2} + {ty:.1f}]);'
            )

            # Opacity keyframe
            script_lines.append(
                f'    layer{i}.opacity.setValueAtTime({t}, {opacity:.1f});'
            )

            # Scale keyframe
            if abs(scale_val - 100.0) > 0.01:
                script_lines.append(
                    f'    layer{i}.scale.setValueAtTime({t}, [{scale_val:.1f}, {scale_val:.1f}]);'
                )

            # Rotation keyframe
            if abs(rotation) > 0.01:
                script_lines.append(
                    f'    layer{i}.rotation.setValueAtTime({t}, {rotation:.2f});'
                )

        # Blur effect (keyframed)
        has_blur_change = False
        for frame in frames:
            if frame["frame_index"] % keyframe_interval != 0 and frame["frame_index"] != total_frames - 1:
                continue
            for transform in frame.get("layer_transforms", []):
                if transform.get("layer_index") == i and transform.get("blur_amount", 0) > 0:
                    has_blur_change = True
                    break
            if has_blur_change:
                break

        if has_blur_change:
            script_lines.extend([
                f'    var blur{i} = layer{i}.Effects.addProperty("ADBE Gaussian Blur 2");',
            ])
            for frame in frames:
                if frame["frame_index"] % keyframe_interval != 0 and frame["frame_index"] != total_frames - 1:
                    continue
                for transform in frame.get("layer_transforms", []):
                    if transform.get("layer_index") == i:
                        blur_val = transform.get("blur_amount", 0.0)
                        t = frame["time_seconds"]
                        script_lines.append(
                            f'    blur{i}.property("Blurriness").setValueAtTime({t}, {blur_val:.1f});'
                        )
                        break

        # Mask wipe support (if mask_progress changes)
        has_mask = any(
            any(
                tr.get("layer_index") == i and tr.get("mask_progress", 0) > 0
                for tr in frame.get("layer_transforms", [])
            )
            for frame in frames
        )

        if has_mask:
            script_lines.extend([
                "",
                f'    // Mask wipe for {layer_name}',
                f'    var mask{i} = layer{i}.Masks.addProperty("Mask");',
                f'    mask{i}.maskMode = MaskMode.SUBTRACT;',
            ])
            for frame in frames:
                if frame["frame_index"] % keyframe_interval != 0 and frame["frame_index"] != total_frames - 1:
                    continue
                for transform in frame.get("layer_transforms", []):
                    if transform.get("layer_index") == i:
                        progress = transform.get("mask_progress", 0.0)
                        angle = transform.get("mask_angle_degrees", 0.0)
                        t = frame["time_seconds"]
                        # Use mask expansion as a proxy for mask_progress
                        expansion = int((1.0 - progress) * 500 - 250)
                        script_lines.append(
                            f'    mask{i}.maskExpansion.setValueAtTime({t}, {expansion});'
                        )
                        break

        # Apply Bezier interpolation for non-linear easing
        easing_type = spec.get("easing", "linear")
        if easing_type != "linear":
            script_lines.extend([
                "",
                f'    // Apply Bezier interpolation for {easing_type} easing',
                f'    for (var k = 1; k <= layer{i}.position.numKeys; k++) {{',
                f'        var easeIn = new KeyframeEase(0.33, 75);',
                f'        var easeOut = new KeyframeEase(0.33, 75);',
                f'        layer{i}.position.setTemporalEaseAtKey(k, [easeIn, easeIn], [easeOut, easeOut]);',
                f'    }}',
            ])

        script_lines.extend([
            "}",
            "",
        ])

    # Final
    script_lines.extend([
        "// Open composition",
        "comp.openInViewer();",
        "",
        f'alert("Composition \\"{comp_name}\\" created with " + comp.numLayers + '
        f'" layers and {spec.get("transition_type", "orbit")} transition animation.");',
    ])

    return "\n".join(script_lines)


# ============================================================================
# PHASE 2.6 — RHYTHMIC PRESET INFRASTRUCTURE
# ============================================================================
#
# 5D Morphospace for Layering Visual Vocabulary
# =============================================
# The five normalized parameters capture the full aesthetic span of layer
# stack composition, from static printmaking registration to kinetic
# cinematic parallax:
#
#   opacity_register   — 0.0=ghost (5–15%), 1.0=opaque (90–100%)
#   blend_depth        — 0.0=multiply/recessive, 1.0=screen/advancing
#   mask_porosity      — 0.0=hard mathematical edge, 1.0=maximum gradient feather
#   stack_density      — 0.0=sparse (2 layers), 1.0=dense (5+ depth layers)
#   temporal_motion    — 0.0=static registered, 1.0=maximum parallax differential
#
# Period design rationale:
#   11  — fills gap 10–12 (microscopy↔diatom/heraldic; unique layering signature)
#   23  — fills gap 22–24 (catastrophe/heraldic/fractal↔microscopy; new gap-filler)
#   20  — shared with microscopy+catastrophe+diatom for strong 4-domain LCM sync
#   28  — reinforces composite beat mechanism (60 − 2×16); tests attractor strengthening
#   40  — engages dominant 16-domain catalog hub (903 occurrences); major resonance

LAYERING_PARAMETER_NAMES = [
    "opacity_register",
    "blend_depth",
    "mask_porosity",
    "stack_density",
    "temporal_motion",
]

# Six canonical states anchoring the layering morphospace
LAYERING_CANONICAL_STATES = {
    "monochrome_print": {
        # Printmaker registration: hard edges, multiply recessive, mid opacity,
        # dense plates, static
        "opacity_register": 0.40,
        "blend_depth": 0.15,
        "mask_porosity": 0.10,
        "stack_density": 0.65,
        "temporal_motion": 0.05,
    },
    "double_exposure": {
        # Photographic dialogue: soft feather, screen advancing, 50% register,
        # two-layer weight, slight camera drift
        "opacity_register": 0.55,
        "blend_depth": 0.85,
        "mask_porosity": 0.55,
        "stack_density": 0.40,
        "temporal_motion": 0.20,
    },
    "architectural_diagram": {
        # Precise overlay: gradient reveal, normal blend, reference opacity,
        # sparse clear hierarchy, static
        "opacity_register": 0.35,
        "blend_depth": 0.50,
        "mask_porosity": 0.40,
        "stack_density": 0.30,
        "temporal_motion": 0.05,
    },
    "parallax_cinematic": {
        # Full-depth motion: two-pass alpha, mixed screen/normal,
        # dominant opacity, five depth layers, high parallax differential
        "opacity_register": 0.75,
        "blend_depth": 0.60,
        "mask_porosity": 0.75,
        "stack_density": 0.85,
        "temporal_motion": 0.90,
    },
    "collage_flat": {
        # Bold cutouts: hard edge, normal blend, opaque elements,
        # medium density, mostly static
        "opacity_register": 0.95,
        "blend_depth": 0.50,
        "mask_porosity": 0.05,
        "stack_density": 0.55,
        "temporal_motion": 0.10,
    },
    "atmospheric_veil": {
        # Ghost layering: gradient/soft feather, screen/overlay advancing,
        # ghost register, sparse, gentle drift
        "opacity_register": 0.10,
        "blend_depth": 0.75,
        "mask_porosity": 0.85,
        "stack_density": 0.25,
        "temporal_motion": 0.45,
    },
}

# Five rhythmic presets with strategically designed periods
LAYERING_RHYTHMIC_PRESETS = {
    "opacity_drift": {
        "state_a": "atmospheric_veil",
        "state_b": "double_exposure",
        "pattern": "sinusoidal",
        "num_cycles": 4,
        "steps_per_cycle": 11,
        "period": 11,
        "description": "Ghost opacity breathing toward dialogue register — "
                        "subliminal veil building to equal-weight photographic blend",
        "period_rationale": "Gap-filler 10–12; unique layering signature between "
                            "microscopy(10) and diatom/heraldic(12)",
    },
    "register_shift": {
        "state_a": "monochrome_print",
        "state_b": "architectural_diagram",
        "pattern": "triangular",
        "num_cycles": 3,
        "steps_per_cycle": 23,
        "period": 23,
        "description": "Printmaker multiply precision oscillating to architectural "
                        "gradient clarity — ink registration sliding to program overlay",
        "period_rationale": "Gap-filler 22–24; between catastrophe/heraldic/fractal(22) "
                            "and microscopy focus_sweep(24)",
    },
    "depth_pulse": {
        "state_a": "architectural_diagram",
        "state_b": "parallax_cinematic",
        "pattern": "sinusoidal",
        "num_cycles": 3,
        "steps_per_cycle": 20,
        "period": 20,
        "description": "Static diagram ascending to full cinematic parallax depth — "
                        "reference layer hierarchy growing into differential motion",
        "period_rationale": "4-domain shared sync: microscopy(20) + catastrophe(20) + "
                            "diatom(20); enables strong three-domain LCM lock",
    },
    "blend_oscillation": {
        "state_a": "double_exposure",
        "state_b": "collage_flat",
        "pattern": "sinusoidal",
        "num_cycles": 4,
        "steps_per_cycle": 28,
        "period": 28,
        "description": "Screen dialogue dissolving to hard-edge opaque cutout — "
                        "screen advancing blend giving way to normal occlusion",
        "period_rationale": "Reinforces composite beat attractor (60 − 2×16 = 28); "
                            "layering adds new coupling to test attractor strengthening",
    },
    "full_stack_resonance": {
        "state_a": "atmospheric_veil",
        "state_b": "parallax_cinematic",
        "pattern": "sinusoidal",
        "num_cycles": 2,
        "steps_per_cycle": 40,
        "period": 40,
        "description": "Ghost atmospheric ascending to maximum cinematic depth stack — "
                        "full traversal of the layering morphospace from veil to motion",
        "period_rationale": "Engages dominant 16-domain catalog hub (903 occurrences); "
                            "adds layering voice to the most powerful known resonance period",
    },
}

# Visual vocabulary types for Phase 2.7 nearest-neighbor prompt generation
# Coordinates represent the morphospace position of each perceptual archetype
LAYERING_VISUAL_TYPES = {
    "printmaker": {
        "coords": {
            "opacity_register": 0.40,
            "blend_depth": 0.15,
            "mask_porosity": 0.10,
            "stack_density": 0.65,
            "temporal_motion": 0.05,
        },
        "keywords": [
            "lithographic overprint layers",
            "multiply blend ink registration",
            "hard-edge plate boundaries",
            "subtractive color mixing",
            "dense multi-plate composition",
            "textural key plate linework",
            "static registered impression",
        ],
    },
    "photographic": {
        "coords": {
            "opacity_register": 0.55,
            "blend_depth": 0.85,
            "mask_porosity": 0.55,
            "stack_density": 0.40,
            "temporal_motion": 0.20,
        },
        "keywords": [
            "screen blend double exposure",
            "advancing luminous overlay",
            "soft-feathered transparency",
            "equal-weight perceptual dialogue",
            "photographic ambiguity",
            "luminosity blend advancing",
            "oscillating figure-ground",
        ],
    },
    "architectural": {
        "coords": {
            "opacity_register": 0.35,
            "blend_depth": 0.50,
            "mask_porosity": 0.40,
            "stack_density": 0.30,
            "temporal_motion": 0.05,
        },
        "keywords": [
            "gradient-reveal program overlay",
            "reference-opacity site context",
            "sparse legible layer hierarchy",
            "technical diagram precision",
            "normal blend clear stacking",
            "spatial analysis transparency",
            "static informational register",
        ],
    },
    "cinematic": {
        "coords": {
            "opacity_register": 0.75,
            "blend_depth": 0.60,
            "mask_porosity": 0.75,
            "stack_density": 0.85,
            "temporal_motion": 0.90,
        },
        "keywords": [
            "multi-depth parallax layers",
            "differential translation rates",
            "dominant foreground subject",
            "two-pass alpha channel isolation",
            "depth-of-field blur cascade",
            "kinetic parallax motion",
            "five-layer cinematic depth",
        ],
    },
    "collage": {
        "coords": {
            "opacity_register": 0.95,
            "blend_depth": 0.50,
            "mask_porosity": 0.05,
            "stack_density": 0.55,
            "temporal_motion": 0.10,
        },
        "keywords": [
            "opaque cutout elements",
            "hard-edge mask boundaries",
            "bold flat compositional stacking",
            "normal-blend occlusion hierarchy",
            "physical collage simulation",
            "decisive edge definition",
            "paper-cut graphic weight",
        ],
    },
    "atmospheric": {
        "coords": {
            "opacity_register": 0.10,
            "blend_depth": 0.75,
            "mask_porosity": 0.85,
            "stack_density": 0.25,
            "temporal_motion": 0.45,
        },
        "keywords": [
            "ghost-opacity veil layering",
            "screen blend atmospheric advance",
            "maximum gradient feathering",
            "subliminal context register",
            "sparse depth atmosphere",
            "soft luminous transparency",
            "gentle drift parallax",
        ],
    },
}


def _generate_oscillation_layering(
    num_steps: int, num_cycles: float, pattern: str
) -> list:
    """Generate oscillation values in [0, 1] for layering preset trajectories."""
    result = []
    for i in range(num_steps):
        t = (2 * math.pi * num_cycles * i) / num_steps
        if pattern == "sinusoidal":
            val = 0.5 * (1 + math.sin(t))
        elif pattern == "triangular":
            t_norm = (num_cycles * i / num_steps) % 1.0
            val = 2 * t_norm if t_norm < 0.5 else 2 * (1 - t_norm)
        elif pattern == "square":
            t_norm = (num_cycles * i / num_steps) % 1.0
            val = 0.0 if t_norm < 0.5 else 1.0
        else:
            val = 0.5 * (1 + math.sin(t))
        result.append(val)
    return result


def _generate_layering_preset_trajectory(preset_name: str) -> list:
    """
    Generate complete trajectory for a Phase 2.6 layering preset.
    Returns list of state dicts (one per step) in 5D parameter space.
    """
    preset = LAYERING_RHYTHMIC_PRESETS[preset_name]
    state_a = LAYERING_CANONICAL_STATES[preset["state_a"]]
    state_b = LAYERING_CANONICAL_STATES[preset["state_b"]]

    total_steps = preset["num_cycles"] * preset["steps_per_cycle"]
    alphas = _generate_oscillation_layering(
        total_steps, preset["num_cycles"], preset["pattern"]
    )

    trajectory = []
    for alpha in alphas:
        state = {
            param: (1.0 - alpha) * state_a[param] + alpha * state_b[param]
            for param in LAYERING_PARAMETER_NAMES
        }
        trajectory.append(state)
    return trajectory


def _euclidean_distance_layering(state: dict, coords: dict) -> float:
    """Euclidean distance between a state and a visual type anchor point."""
    return math.sqrt(
        sum(
            (state.get(p, 0.5) - coords[p]) ** 2
            for p in LAYERING_PARAMETER_NAMES
        )
    )


def _extract_layering_visual_vocabulary(state: dict, strength: float = 1.0) -> dict:
    """
    Extract visual vocabulary for a layering state via nearest-neighbor matching.

    Finds the closest visual archetype in 5D morphospace and returns
    keywords weighted by strength and proximity.

    Args:
        state: Dict mapping LAYERING_PARAMETER_NAMES → float values
        strength: Blend weight [0.0, 1.0]

    Returns:
        Nearest visual type, distance, and selected keywords
    """
    min_dist = float("inf")
    nearest_type = None

    for type_name, type_data in LAYERING_VISUAL_TYPES.items():
        dist = _euclidean_distance_layering(state, type_data["coords"])
        if dist < min_dist:
            min_dist = dist
            nearest_type = type_name

    type_data = LAYERING_VISUAL_TYPES[nearest_type]
    num_keywords = max(2, round(strength * len(type_data["keywords"])))

    return {
        "nearest_type": nearest_type,
        "distance": round(min_dist, 4),
        "strength": strength,
        "keywords": type_data["keywords"][:num_keywords],
        "all_types_distances": {
            name: round(_euclidean_distance_layering(state, data["coords"]), 4)
            for name, data in LAYERING_VISUAL_TYPES.items()
        },
    }


# ============================================================================
# PHASE 2.6 TOOLS
# ============================================================================

@mcp.tool()
def get_layering_canonical_states() -> dict:
    """
    List all canonical layering states with their 5D morphospace coordinates.

    LAYER 1 TAXONOMY — 0 tokens

    Returns the six anchoring states spanning the full compositional spectrum
    of layering visual vocabulary, from ghost-opacity atmospheric veils to
    full-depth cinematic parallax.

    Morphospace dimensions:
      opacity_register  — 0.0=ghost (5–15%) ↔ 1.0=opaque (90–100%)
      blend_depth       — 0.0=multiply/recessive ↔ 1.0=screen/advancing
      mask_porosity     — 0.0=hard mathematical edge ↔ 1.0=maximum gradient feather
      stack_density     — 0.0=sparse 2-layer ↔ 1.0=dense 5+ depth layer
      temporal_motion   — 0.0=static registered ↔ 1.0=maximum parallax differential
    """
    return {
        "parameter_names": LAYERING_PARAMETER_NAMES,
        "parameter_semantics": {
            "opacity_register": (
                "0.0=ghost/subliminal (5–15%), 0.5=dialogue/ambiguous (50–60%), "
                "1.0=opaque/solid (90–100%)"
            ),
            "blend_depth": (
                "0.0=multiply (recedes, darkens, absorbs light), "
                "0.5=normal (clear occlusion), "
                "1.0=screen (advances, lightens, emits)"
            ),
            "mask_porosity": (
                "0.0=hard edge (geometric precision), "
                "0.5=soft feather (photographic integration), "
                "1.0=gradient reveal (spatial progression)"
            ),
            "stack_density": (
                "0.0=sparse (2 layers, clear hierarchy), "
                "1.0=dense (5+ layers, parallax depth field)"
            ),
            "temporal_motion": (
                "0.0=static (print/diagram), "
                "0.5=gentle drift, "
                "1.0=full parallax differential (cinematic depth)"
            ),
        },
        "canonical_states": LAYERING_CANONICAL_STATES,
        "state_descriptions": {
            "monochrome_print": (
                "Printmaker registration: multiply blend, hard plate edges, "
                "dense multi-plate stack, static"
            ),
            "double_exposure": (
                "Photographic dialogue: screen advancing, soft feather, "
                "equal-weight 50% opacity, slight drift"
            ),
            "architectural_diagram": (
                "Precise overlay: normal blend, gradient reveal, "
                "reference opacity, sparse hierarchy, static"
            ),
            "parallax_cinematic": (
                "Full-depth motion: mixed modes, two-pass alpha edges, "
                "dominant opacity, five depth layers, high parallax"
            ),
            "collage_flat": (
                "Bold cutouts: normal blend, hard edge, opaque elements, "
                "medium density, mostly static"
            ),
            "atmospheric_veil": (
                "Ghost layering: screen/overlay advancing, maximum feather, "
                "ghost register, sparse, gentle drift"
            ),
        },
    }


@mcp.tool()
def get_layering_rhythmic_presets() -> dict:
    """
    List all Phase 2.6 rhythmic presets with periods and transition descriptions.

    LAYER 1 TAXONOMY — 0 tokens

    Returns five canonical oscillation presets with strategically chosen periods
    designed for cross-domain resonance in multi-domain attractor composition:

      opacity_drift          — period 11 (gap-filler 10–12, layering signature)
      register_shift         — period 23 (gap-filler 22–24, between fractal and microscopy)
      depth_pulse            — period 20 (4-domain shared: microscopy+catastrophe+diatom)
      blend_oscillation      — period 28 (reinforces composite beat attractor 60−2×16)
      full_stack_resonance   — period 40 (engages dominant 16-domain catalog hub)
    """
    presets_out = {}
    for name, preset in LAYERING_RHYTHMIC_PRESETS.items():
        presets_out[name] = {
            "period": preset["period"],
            "pattern": preset["pattern"],
            "state_a": preset["state_a"],
            "state_b": preset["state_b"],
            "num_cycles": preset["num_cycles"],
            "steps_per_cycle": preset["steps_per_cycle"],
            "total_steps": preset["num_cycles"] * preset["steps_per_cycle"],
            "description": preset["description"],
            "period_rationale": preset["period_rationale"],
        }

    return {
        "presets": presets_out,
        "period_landscape": {
            "layering_periods": [11, 20, 23, 28, 40],
            "existing_domain_periods": {
                "microscopy": [10, 16, 20, 24, 30],
                "nuclear": [15, 18],
                "catastrophe": [15, 18, 20, 22, 25],
                "diatom": [12, 15, 18, 20, 30],
                "heraldic": [12, 16, 22, 25, 30],
                "fractal": [13, 17, 22, 26, 32],
            },
            "gaps_filled_by_layering": [
                "Period 11: gap between microscopy(10) and diatom/heraldic(12)",
                "Period 23: gap between catastrophe/heraldic/fractal(22) and microscopy(24)",
            ],
            "cross_domain_resonances": [
                "Period 20: layering + microscopy + catastrophe + diatom = 4-domain LCM sync",
                "Period 28: layering reinforces known composite beat (60 − 2×16)",
                "Period 40: layering joins dominant 16-domain catalog hub",
            ],
            "predictions": {
                "period_11": "Novel gap-filler; expects ~5–8% basin in 7-domain system",
                "period_23": "Novel gap-filler; expects ~3–5% basin",
                "period_20": "Strong LCM sync; may strengthen existing 4-domain attractor",
                "period_28": "Composite beat reinforcement; may increase 8.4%→? basin",
                "period_40": "Hub engagement; will test whether domain presence strengthens "
                             "or dilutes the catalog-dominant period",
            },
        },
    }


@mcp.tool()
def apply_layering_preset(
    preset_name: Literal[
        "opacity_drift",
        "register_shift",
        "depth_pulse",
        "blend_oscillation",
        "full_stack_resonance",
    ],
    num_keyframes: int = 8,
) -> dict:
    """
    Apply a Phase 2.6 layering preset and return sampled keyframe states.

    LAYER 2 DETERMINISTIC — 0 tokens

    Generates the complete oscillation trajectory for the requested preset,
    then samples evenly-spaced keyframes. Each keyframe state can be passed
    directly to generate_layering_attractor_prompt() or used to inform
    per-frame layer stack parameter selection.

    Each keyframe includes a ``layer_stack_hint`` translating the 5D
    morphospace position back into concrete layering vocabulary — the
    opacity range, dominant blend mode, and recommended mask treatment at
    that point in the oscillation.

    Args:
        preset_name: One of the five canonical presets
        num_keyframes: Number of keyframe states to return (2–32)

    Returns:
        Preset metadata, trajectory info, and sampled keyframe states
    """
    num_keyframes = max(2, min(32, num_keyframes))

    preset = LAYERING_RHYTHMIC_PRESETS[preset_name]
    trajectory = _generate_layering_preset_trajectory(preset_name)
    total_steps = len(trajectory)

    indices = [
        round(i * (total_steps - 1) / (num_keyframes - 1))
        for i in range(num_keyframes)
    ]

    keyframes = []
    for idx, step_idx in enumerate(indices):
        state = trajectory[step_idx]

        # Translate morphospace values back to concrete layering vocabulary
        op = state["opacity_register"]
        if op < 0.18:
            opacity_label = "ghost (5–15%)"
        elif op < 0.45:
            opacity_label = "reference (25–40%)"
        elif op < 0.65:
            opacity_label = "dialogue (50–60%)"
        elif op < 0.88:
            opacity_label = "dominant (70–85%)"
        else:
            opacity_label = "opaque (90–100%)"

        bd = state["blend_depth"]
        if bd < 0.30:
            blend_label = "multiply (recessive)"
        elif bd < 0.60:
            blend_label = "normal / overlay"
        else:
            blend_label = "screen (advancing)"

        mp = state["mask_porosity"]
        if mp < 0.20:
            mask_label = "hard_edge"
        elif mp < 0.55:
            mask_label = "soft_feather"
        else:
            mask_label = "gradient_reveal"

        tm = state["temporal_motion"]
        motion_label = (
            "static" if tm < 0.15
            else "gentle drift" if tm < 0.45
            else "moderate parallax" if tm < 0.70
            else "high parallax"
        )

        keyframes.append(
            {
                "keyframe_index": idx,
                "trajectory_step": step_idx,
                "phase_fraction": round(step_idx / (total_steps - 1), 3),
                "parameters": {k: round(v, 4) for k, v in state.items()},
                "layer_stack_hint": {
                    "opacity_label": opacity_label,
                    "blend_label": blend_label,
                    "mask_label": mask_label,
                    "motion_label": motion_label,
                    "recommended_depth_layers": max(
                        2, round(state["stack_density"] * 5)
                    ),
                },
            }
        )

    return {
        "preset_name": preset_name,
        "period": preset["period"],
        "pattern": preset["pattern"],
        "state_a": preset["state_a"],
        "state_b": preset["state_b"],
        "total_trajectory_steps": total_steps,
        "description": preset["description"],
        "period_rationale": preset["period_rationale"],
        "num_keyframes": num_keyframes,
        "keyframes": keyframes,
        "usage_note": (
            "Pass keyframe['parameters'] to generate_layering_attractor_prompt(). "
            "Use keyframe['layer_stack_hint'] to configure build_layer_stack() "
            "with opacity, blend mode, and mask settings matching this "
            "morphospace position."
        ),
    }


# ============================================================================
# PHASE 2.7 — ATTRACTOR VISUALIZATION PROMPT GENERATION
# ============================================================================

@mcp.tool()
def generate_layering_attractor_prompt(
    state: Optional[Dict[str, float]] = None,
    preset_name: Optional[Literal[
        "opacity_drift",
        "register_shift",
        "depth_pulse",
        "blend_oscillation",
        "full_stack_resonance",
    ]] = None,
    preset_keyframe: int = 0,
    mode: Literal["composite", "split_view", "sequence"] = "composite",
    strength: float = 1.0,
) -> dict:
    """
    Generate image-generation prompt from a layering attractor state.

    LAYER 3 SYNTHESIS — uses visual vocabulary nearest-neighbor extraction

    Translates a 5D layering morphospace position into concrete visual
    descriptors suitable for ComfyUI, Stable Diffusion, or DALL-E.
    Prompts describe the compositional *feel* — transparency register,
    blend character, edge treatment, motion quality — rather than content,
    making them universal across subject matter.

    Accepts either:
      - A direct state dict (from apply_layering_preset keyframe)
      - A preset name + keyframe index to auto-sample

    Args:
        state: Dict with LAYERING_PARAMETER_NAMES values (overrides preset sampling)
        preset_name: Preset to sample from (if state not provided)
        preset_keyframe: Which keyframe to use when sampling (0-indexed)
        mode: "composite" = single blended prompt,
              "split_view" = separate prompts per compositional aspect,
              "sequence" = three-keyframe oscillation progression
        strength: Vocabulary blend weight [0.0–1.0]

    Returns:
        Generated prompt(s) with vocabulary analysis and composition guidance
    """
    # Resolve state
    if state is None:
        if preset_name is None:
            preset_name = "depth_pulse"
        kf_data = apply_layering_preset(
            preset_name, num_keyframes=max(8, preset_keyframe + 1)
        )
        kf_idx = min(preset_keyframe, len(kf_data["keyframes"]) - 1)
        state = kf_data["keyframes"][kf_idx]["parameters"]
        source_info = f"preset '{preset_name}' keyframe {kf_idx}"
    else:
        source_info = "provided state"

    vocab = _extract_layering_visual_vocabulary(state, strength=strength)
    nearest_type = vocab["nearest_type"]
    keywords = vocab["keywords"]

    # Translate opacity register to concrete range string
    op = state.get("opacity_register", 0.5)
    opacity_str = (
        "ghost opacity (5–15%)" if op < 0.18
        else "reference opacity (25–40%)" if op < 0.45
        else "dialogue opacity (50–60%)" if op < 0.65
        else "dominant opacity (70–85%)" if op < 0.88
        else "opaque (90–100%)"
    )

    # Translate blend depth
    bd = state.get("blend_depth", 0.5)
    blend_str = (
        "multiply blend receding into substrate" if bd < 0.30
        else "normal blend clear occlusion hierarchy" if bd < 0.60
        else "screen blend advancing toward viewer"
    )

    # Translate temporal motion
    tm = state.get("temporal_motion", 0.5)
    motion_str = (
        "static registered composition" if tm < 0.15
        else "gentle atmospheric drift" if tm < 0.45
        else "moderate parallax depth" if tm < 0.70
        else "high-differential parallax motion"
    )

    # Translate mask porosity
    mp = state.get("mask_porosity", 0.5)
    mask_str = (
        "hard mathematical edge precision" if mp < 0.20
        else "soft-feathered photographic integration" if mp < 0.55
        else "gradient reveal spatial progression"
    )

    if mode == "composite":
        keyword_str = ", ".join(keywords)
        prompt = (
            f"{keyword_str}, {opacity_str}, {blend_str}, "
            f"{mask_str}, {motion_str}, "
            f"layered transparency composition, visual vocabulary depth"
        )
        result = {
            "mode": "composite",
            "source": source_info,
            "prompt": prompt,
            "vocabulary_analysis": {
                "nearest_type": nearest_type,
                "distance": vocab["distance"],
                "keywords_used": keywords,
                "opacity_label": opacity_str,
                "blend_label": blend_str,
                "mask_label": mask_str,
                "motion_label": motion_str,
            },
        }

    elif mode == "split_view":
        # Separate prompts per compositional dimension
        structure_prompt = (
            f"{', '.join(keywords[:3])}, {mask_str}, "
            f"layered compositional structure"
        )
        transparency_prompt = (
            f"{', '.join(keywords[3:5])}, {opacity_str}, {blend_str}"
        )
        motion_prompt = (
            f"{motion_str}, depth-graded layer separation, "
            f"stack density {round(state.get('stack_density', 0.5), 2):.0%}"
        )
        result = {
            "mode": "split_view",
            "source": source_info,
            "prompts": {
                "structure_and_edges": structure_prompt,
                "transparency_and_blend": transparency_prompt,
                "motion_and_depth": motion_prompt,
            },
            "combined_prompt": f"{structure_prompt}, {transparency_prompt}, {motion_prompt}",
            "vocabulary_analysis": {
                "nearest_type": nearest_type,
                "distance": vocab["distance"],
                "all_distances": vocab["all_types_distances"],
            },
        }

    elif mode == "sequence":
        if preset_name is None:
            preset_name = "depth_pulse"
        traj = apply_layering_preset(preset_name, num_keyframes=3)
        sequence_prompts = []
        for kf in traj["keyframes"]:
            kf_state = kf["parameters"]
            kf_vocab = _extract_layering_visual_vocabulary(kf_state, strength=strength)
            kf_keywords = ", ".join(kf_vocab["keywords"][:4])
            hint = kf["layer_stack_hint"]
            kf_prompt = (
                f"{kf_keywords}, {hint['opacity_label']}, "
                f"{hint['blend_label']}, {hint['motion_label']}"
            )
            sequence_prompts.append(
                {
                    "keyframe": kf["keyframe_index"],
                    "phase": kf["phase_fraction"],
                    "nearest_type": kf_vocab["nearest_type"],
                    "prompt": kf_prompt,
                }
            )
        result = {
            "mode": "sequence",
            "preset": preset_name,
            "period": LAYERING_RHYTHMIC_PRESETS[preset_name]["period"],
            "sequence_prompts": sequence_prompts,
            "transition_description": LAYERING_RHYTHMIC_PRESETS[preset_name][
                "description"
            ],
        }

    else:
        result = {"error": f"Unknown mode: {mode}"}

    return result


@mcp.tool()
def get_layering_domain_registry_config() -> dict:
    """
    Export layering domain configuration for Tier 4D multi-domain composition.

    LAYER 1 TAXONOMY — 0 tokens

    Returns the complete domain specification required by domain_registry.py,
    enabling layering visual vocabulary to participate in emergent attractor
    discovery alongside microscopy, nuclear, catastrophe, diatom, heraldic,
    and fractal domains.

    Period design summary:
      11 — gap-filler 10–12 (unique layering signature)
      20 — 4-domain shared LCM with microscopy + catastrophe + diatom
      23 — gap-filler 22–24 (unique, fills narrow gap in crowded region)
      28 — reinforces composite beat attractor (60 − 2×16)
      40 — engages dominant 16-domain catalog hub (903 occurrences)
    """
    presets_config = {}
    for name, preset in LAYERING_RHYTHMIC_PRESETS.items():
        presets_config[name] = {
            "period": preset["period"],
            "pattern": preset["pattern"],
            "state_a_id": preset["state_a"],
            "state_b_id": preset["state_b"],
            "state_a_coords": LAYERING_CANONICAL_STATES[preset["state_a"]],
            "state_b_coords": LAYERING_CANONICAL_STATES[preset["state_b"]],
            "description": preset["description"],
            "period_rationale": preset["period_rationale"],
        }

    return {
        "domain_id": "layering",
        "display_name": "Layering Visual Vocabulary",
        "description": (
            "Compositional layer stack parameter space — opacity semantics, "
            "blend mode depth effects, mask edge treatment, stack density, "
            "and parallax temporal motion from ghost veil to cinematic depth"
        ),
        "mcp_server": "layering-visual-vocabulary-mcp",
        "parameter_names": LAYERING_PARAMETER_NAMES,
        "parameter_count": len(LAYERING_PARAMETER_NAMES),
        "canonical_states": LAYERING_CANONICAL_STATES,
        "canonical_state_count": len(LAYERING_CANONICAL_STATES),
        "presets": presets_config,
        "periods": [p["period"] for p in LAYERING_RHYTHMIC_PRESETS.values()],
        "visual_types": {
            name: {
                "coords": data["coords"],
                "keyword_count": len(data["keywords"]),
                "sample_keywords": data["keywords"][:3],
            }
            for name, data in LAYERING_VISUAL_TYPES.items()
        },
        "period_landscape_analysis": {
            "gaps_filled": [11, 23],
            "shared_periods": [20],
            "attractor_reinforcements": [28],
            "hub_engagements": [40],
            "expected_interactions": {
                "new_gap_fillers": "Periods 11 and 23 (layering-unique)",
                "four_domain_sync": "Period 20 with microscopy+catastrophe+diatom",
                "composite_beat_test": "Period 28 — will domain presence strengthen 8.4% attractor?",
                "hub_resonance": "Period 40 — joins the most powerful known emergent period",
            },
        },
        "composition_compatibility": {
            "high": ["microscopy", "fractal", "diatom"],
            "moderate": ["catastrophe", "heraldic"],
            "note": (
                "Microscopy shares temporal oscillation character; "
                "fractal shares complexity-hierarchy dimension; "
                "diatom shares surface-density parameter. "
                "Nuclear aesthetics may suppress emergence (known nuclear effect)."
            ),
        },
        "registration_snippet": """
# In domain_registry.py initialize_registry():
from layering_domain import register_layering_domain
register_layering_domain()

# Or pass get_layering_domain_registry_config() result directly:
# config = layering_mcp.get_layering_domain_registry_config()
# DOMAIN_REGISTRY['layering'] = DomainConfig(**config)
        """.strip(),
    }


@mcp.tool()
def get_server_info() -> dict:
    """
    Get complete server information including Phase 2.6 and 2.7 capabilities.

    Returns architecture overview, all available tools, and integration status.
    """
    return {
        "server": "layering-visual-vocabulary-mcp",
        "version": "2.0.0",
        "architecture": (
            "Layering visual vocabulary + two-pass alpha + AE parallax export "
            "+ Phase 2.6 rhythmic presets + Phase 2.7 attractor visualization"
        ),
        "layers": {
            "layer_1_taxonomy": {
                "description": "Pure categorical retrieval (0 tokens)",
                "tools": [
                    "translate_domain_term",
                    "get_compositional_pattern",
                    "get_parallax_depth_mapping",
                    "get_transition_patterns",
                    "get_layering_canonical_states",
                    "get_layering_rhythmic_presets",
                    "get_layering_domain_registry_config",
                ],
            },
            "layer_2_computation": {
                "description": "Deterministic computation (0 tokens)",
                "tools": [
                    "build_layer_stack",
                    "calculate_opacity_semantic",
                    "validate_layer_stack",
                    "compute_layer_transitions",
                    "apply_layering_preset",
                ],
            },
            "layer_3_synthesis": {
                "description": "Synthesis preparation (Claude token cost)",
                "tools": [
                    "generate_comfyui_workflow",
                    "export_ae_project",
                    "get_two_pass_alpha_guidance",
                    "get_intentionality_explanation",
                    "generate_layering_attractor_prompt",
                ],
            },
        },
        "phase_2_6": {
            "status": "complete",
            "canonical_states": list(LAYERING_CANONICAL_STATES.keys()),
            "presets": {
                name: {
                    "period": p["period"],
                    "pattern": p["pattern"],
                    "description": p["description"],
                }
                for name, p in LAYERING_RHYTHMIC_PRESETS.items()
            },
            "periods": [11, 20, 23, 28, 40],
            "period_design": (
                "Gap-filling (11, 23) + 4-domain LCM sync (20) + "
                "composite beat reinforcement (28) + 16-domain hub engagement (40)"
            ),
        },
        "phase_2_7": {
            "status": "complete",
            "visual_types": list(LAYERING_VISUAL_TYPES.keys()),
            "prompt_modes": ["composite", "split_view", "sequence"],
            "target_generators": ["ComfyUI", "Stable Diffusion", "DALL-E"],
            "vocabulary_method": "Euclidean nearest-neighbor in 5D morphospace",
        },
        "existing_capabilities": {
            "two_pass_alpha": True,
            "ae_extendscript_export": True,
            "orbit_driven_transitions": True,
            "parallax_depth_animation": True,
            "comfyui_workflow_generation": True,
        },
        "tier_4d_ready": True,
        "tier_4d_note": (
            "Call get_layering_domain_registry_config() for complete Tier 4D "
            "registration spec. Layering periods [11, 20, 23, 28, 40] selected "
            "for maximum interaction with existing attractor landscape — "
            "two new gap-fillers, one LCM sync reinforcement, one composite "
            "beat test, one dominant hub engagement."
        ),
    }


# ============================================================================
# RUN SERVER
# ============================================================================

if __name__ == "__main__":
    mcp.run()
