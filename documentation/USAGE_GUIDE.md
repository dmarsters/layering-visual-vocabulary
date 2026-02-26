# Layering Visual Vocabulary - Usage Guide

## Table of Contents
1. [Quick Start](#quick-start)
2. [Domain Vocabulary Reference](#domain-vocabulary-reference)
3. [Compositional Patterns](#compositional-patterns)
4. [Functor Composition](#functor-composition)
5. [Integration Examples](#integration-examples)
6. [Intentionality Principles](#intentionality-principles)
7. [Advanced Techniques](#advanced-techniques)

---

## Quick Start

### Basic Layer Stack Creation

```python
# Create an architectural site analysis
result = translate_layering_intent(
    intent="Show existing site with proposed program",
    domain_vocabulary="architect",
    reveal_strategy="progressive_disclosure",
    layer_count=4
)

# Result contains:
# - layers: Array of layer specifications
# - intentionality: Semantic description
# - domain_vocabulary: Source domain
# - composition_mode: Strategy used
```

### Using Pre-configured Patterns

```python
# Retrieve printmaking overprint pattern
result = get_compositional_pattern(
    pattern_name="printmaking_overprint"
)

# Pattern includes:
# - Base key plate (100% opaque, hard edges)
# - Color layers (40% multiply, textural masks)
# - Intentionality: "Traditional registration-based color separation"
```

---

## Domain Vocabulary Reference

### Architect

**Use when**: Creating site analysis, urban planning, program diagrams

**Key terms**:
```python
# Site context - existing conditions
translate_domain_term(domain="architect", term="site_context")
# → 40% opacity, multiply blend, base position, soft feather

# Program overlay - proposed interventions
translate_domain_term(domain="architect", term="program_overlay")
# → 60% opacity, screen blend, mid position, gradient reveal

# Circulation diagram - movement patterns
translate_domain_term(domain="architect", term="circulation_diagram")
# → 80% opacity, normal blend, top position, hard edge
```

**Intentionality**:
- **Site context recedes** (multiply): Existing conditions provide foundation without dominating
- **Program advances** (screen): Proposed future glows forward spatially
- **Circulation on top**: Movement patterns need clarity (hard edges, high opacity)

**Example workflow**:
```python
# Step 1: Get pre-configured pattern
site_analysis = get_compositional_pattern("architectural_site_analysis")

# Step 2: Validate
validation = validate_layer_stack(site_analysis)
# Check validation["valid"] and validation["warnings"]

# Step 3: Generate ComfyUI workflow
workflow = generate_comfyui_workflow(
    layer_stack=site_analysis,
    image_width=3000,
    image_height=2000
)
```

---

### Printmaker

**Use when**: Creating color separations, overprinting effects, registration-based compositions

**Key terms**:
```python
# Key plate - defines edges/structure
translate_domain_term(domain="printmaker", term="key_plate")
# → 100% opacity, normal blend, base position, hard edge

# Overprint - color layer with ink overlap
translate_domain_term(domain="printmaker", term="overprint")
# → 40% opacity, multiply blend, mid position, textural mask

# Ghost impression - barely visible layer
translate_domain_term(domain="printmaker", term="ghost_impression")
# → 15% opacity, multiply blend, atmospheric position
```

**Intentionality**:
- **Key plate first**: Structure before color (physical printing process)
- **Multiply for color**: Mimics real ink absorption/darkening
- **Textural masks**: Simulate paper texture and ink irregularities

**Example workflow**:
```python
# Create traditional three-color overprint
pattern = get_compositional_pattern("printmaking_overprint")

# Get intentionality explanation
explanation = get_intentionality_explanation(
    opacity=0.40,
    blend_mode="multiply",
    mask_treatment="textural_mask"
)
# Explains: "Multiply mimics shadow (light absorption)"
# Explains: "Textural masks simulate material quality"
```

---

### Cartographer

**Use when**: Creating thematic maps, data overlays, geographic visualizations

**Key terms**:
```python
# Base map - geographic foundation
translate_domain_term(domain="cartographer", term="base_map")
# → 80% opacity, normal blend, hard edge

# Thematic overlay - data visualization
translate_domain_term(domain="cartographer", term="thematic_overlay")
# → 60% opacity, screen blend, data-driven mask

# Hillshade - terrain subtle context
translate_domain_term(domain="cartographer", term="hillshade")
# → 20% opacity, multiply blend, atmospheric position
```

**Intentionality**:
- **Hillshade recedes**: Terrain context without competing with data
- **Thematic advances** (screen): Data should pop forward visually
- **Data-driven masks**: Masks based on value thresholds (e.g., elevation ranges)

**Example workflow**:
```python
# Build custom cartographic stack
layers = [
    translate_domain_term("cartographer", "hillshade"),
    translate_domain_term("cartographer", "base_map"),
    translate_domain_term("cartographer", "thematic_overlay"),
]

# Compose into stack
result = compose_multi_domain_layers(
    layer_inputs=layers,
    composition_strategy="coherent"
)
```

---

### Photographer

**Use when**: Creating double exposures, texture overlays, vignettes

**Key terms**:
```python
# Double exposure - temporal/spatial superposition
translate_domain_term(domain="photographer", term="double_exposure")
# → 50% opacity, screen blend, soft feather

# Texture overlay - add material quality
translate_domain_term(domain="photographer", term="texture_overlay")
# → 30% opacity, overlay blend, textural mask

# Vignette - edge darkening
translate_domain_term(domain="photographer", term="vignette")
# → 40% opacity, multiply blend, gradient reveal
```

**Intentionality**:
- **Screen for ethereal**: Double exposure uses glow logic for dream/memory quality
- **Overlay for texture**: Preserves underlying value while adding surface variation
- **Gradient vignette**: Directional fade from edges creates focus

**Example workflow**:
```python
# Create double exposure effect
pattern = get_compositional_pattern("photographic_double_exposure")

# Layers:
# 1. Primary subject: 70% opacity, normal, soft feather
# 2. Secondary subject: 50% opacity, screen, gradient reveal

# The screen blend at 50% creates "dialogue" between subjects
# (oscillating attention, temporal collapse)
```

---

## Compositional Patterns

### Pattern: Architectural Site Analysis

**When to use**: Urban planning, site diagrams, program overlays

**Stack structure**:
```
Floating (z=4): Labels/annotations (100% opaque, normal, hard edge)
Top (z=3): Program zones (50% screen, gradient reveal)
Mid (z=2): Property boundaries (70% multiply, hard edge)
Base (z=1): Aerial photograph (60% normal, soft feather)
```

**Narrative flow** (bottom to top):
1. Existing reality (aerial photo, slightly transparent)
2. Legal constraints (boundaries darken/recede)
3. Proposed future (program glows/advances)
4. Meta-information (labels outside spatial hierarchy)

**Retrieve**:
```python
get_compositional_pattern("architectural_site_analysis")
```

---

### Pattern: Printmaking Overprint

**When to use**: Color separation, traditional print aesthetics

**Stack structure**:
```
Mid (z=2): Color layer 2 (30% multiply, textural mask)
Mid (z=2): Color layer 1 (40% multiply, textural mask)
Base (z=1): Key plate (100% normal, hard edge)
```

**Narrative flow**:
1. Structure defined (key plate, black/dark)
2. First color overlay (multiply darkens overlaps)
3. Second color overlay (compound multiply effect)

**Physical world analogy**: Real printmaking registration process

**Retrieve**:
```python
get_compositional_pattern("printmaking_overprint")
```

---

### Pattern: Photographic Double Exposure

**When to use**: Temporal superposition, memory effects, dream sequences

**Stack structure**:
```
Mid (z=2): Secondary subject (50% screen, gradient reveal)
Base (z=1): Primary subject (70% normal, soft feather)
```

**Narrative flow**:
1. Primary reality (dominant but not opaque)
2. Secondary reality (glows through via screen blend)

**Perceptual effect**: Equal weight creates oscillating attention between layers

**Retrieve**:
```python
get_compositional_pattern("photographic_double_exposure")
```

---

## Functor Composition

### Three Composition Orders

The layering server can integrate with cropping and grid servers in different orders, creating different aesthetic results:

#### 1. Coherent Flow: Crop → Grid → Layer

**Sequence**:
```
Cropping → Grid Composition → Layering
```

**Intentionality**: Establish boundaries, organize within, then stack

**Result**: Unified, hierarchical, readable composition

**Example**:
```python
# Step 1: Crop to aspect ratio
crop_params = {"aspect": "cinematic", "placement": "thirds"}

# Step 2: Apply grid
grid_params = {"type": "golden_ratio", "subdivisions": 3}

# Step 3: Layer final elements
layers = [
    {"content": "cropped_grid_cell_1", "position": "base", ...},
    {"content": "cropped_grid_cell_2", "position": "top", ...}
]

result = compose_multi_domain_layers(
    layer_inputs=layers,
    composition_strategy="coherent"
)
```

---

#### 2. Collage Flow: Grid → Crop → Layer

**Sequence**:
```
Grid Composition → Cropping → Layering
```

**Intentionality**: Organize, fragment, then stack pieces

**Result**: Fragmented, multi-vocal, energetic composition

**Example**:
```python
# Step 1: Create grid
grid_params = {"type": "modular", "cells": 9}

# Step 2: Crop across grid boundaries (violates containment)
crop_params = {"cuts_across_cells": True}

# Step 3: Stack fragments with offsets
layers = [
    {"content": "fragment_1", "position": "mid", "relationship": "rotated"},
    {"content": "fragment_2", "position": "mid", "relationship": "offset"}
]

result = compose_multi_domain_layers(
    layer_inputs=layers,
    composition_strategy="collage"
)
```

**Why this creates collage effects**:
- Grid creates structure
- Crop violates that structure (fragments)
- Layer shows fragments with spatial disruption

---

#### 3. Depth Flow: Layer → Crop → Grid

**Sequence**:
```
Layering → Cropping → Grid Composition
```

**Intentionality**: Establish depth, crop for focus, organize each plane

**Result**: Atmospheric, spatial, dimensional composition

**Example**:
```python
# Step 1: Establish depth hierarchy
layers = [
    {"position": "atmospheric", "opacity": 0.15, "blend": "multiply"},
    {"position": "base", "opacity": 0.80, "blend": "normal"},
    {"position": "top", "opacity": 1.00, "blend": "screen"}
]

result = compose_multi_domain_layers(
    layer_inputs=layers,
    composition_strategy="depth_focused"
)

# Step 2: Crop each layer independently
# Step 3: Grid organize within each depth plane
```

---

## Integration Examples

### Example 1: Heraldry + Jazz + Layering

**Scenario**: Compose heraldic blazon with jazz improvisation structure

```python
# Step 1: Get heraldic blazon output
heraldry_output = {
    "content_description": "quarterly_gules_azure",
    "position": "base",
    "opacity": 0.80,
    "blend_mode": "normal",
    "mask_treatment": "hard_edge"
}

# Step 2: Get jazz structure output
jazz_output = {
    "content_description": "statement_development_resolution",
    "position": "mid",
    "opacity": 0.60,
    "blend_mode": "screen",
    "mask_treatment": "soft_feather"
}

# Step 3: Compose via layering server
composed = compose_multi_domain_layers(
    layer_inputs=[heraldry_output, jazz_output],
    composition_strategy="coherent"
)

# Step 4: Validate
validation = validate_layer_stack(composed)

# Step 5: Generate workflow
workflow = generate_comfyui_workflow(composed)
```

**Result**: Heraldic geometry (hard edges, opaque) provides foundation while jazz structure (screen blend, softer) creates temporal overlay

---

### Example 2: Grid + Crop + Layer (Collage Mode)

**Scenario**: Create fragmented collage using grid-then-crop flow

```python
# Step 1: Create grid composition
grid_cells = [
    {"cell_id": 1, "content": "image_a"},
    {"cell_id": 2, "content": "image_b"},
    {"cell_id": 3, "content": "image_c"}
]

# Step 2: Crop across grid boundaries
cropped_fragments = [
    {"content": "grid_fragment_1", "violates_cell_1"},
    {"content": "grid_fragment_2", "violates_cell_2_and_3"}
]

# Step 3: Layer fragments with spatial disruption
layers = [
    {
        "content_description": "grid_fragment_1",
        "position": "mid",
        "opacity": 0.85,
        "blend_mode": "normal",
        "mask_treatment": "hard_edge"
    },
    {
        "content_description": "grid_fragment_2",
        "position": "mid",
        "opacity": 0.85,
        "blend_mode": "multiply",
        "mask_treatment": "hard_edge"
    }
]

result = compose_multi_domain_layers(
    layer_inputs=layers,
    composition_strategy="collage"
)

# Collage strategy adds:
# - Offsets (20px, -15px variations)
# - Rotations (5°, -3° variations)
# - Relationship: "offset" instead of "aligned"
```

---

## Intentionality Principles

### Opacity Semantics

**Ghost (5-15%)**:
```python
get_intentionality_explanation(opacity=0.10)

# Returns:
# {
#   "perceptual_mechanism": "Below threshold of sustained attention",
#   "cognitive_effect": "Peripheral awareness without focus demand",
#   "why_it_works": "Creates subliminal context without cognitive load",
#   "use_when": "Watermarks, subtle texture, atmospheric depth"
# }
```

**Dialogue (50-60%)**:
```python
get_intentionality_explanation(opacity=0.55)

# Returns:
# {
#   "perceptual_mechanism": "Equal visual weight creates perceptual oscillation",
#   "cognitive_effect": "Viewer alternates attention between layers",
#   "why_it_works": "Ambiguous hierarchy forces active engagement",
#   "use_when": "Double exposure, comparative analysis, temporal blend"
# }
```

---

### Blend Mode Physics

**Multiply (Shadow Logic)**:
```python
get_intentionality_explanation(blend_mode="multiply")

# Returns:
# {
#   "physics": "light_absorption",
#   "spatial_effect": "recedes_spatially",
#   "why_it_works": "Darkening mimics shadow and atmospheric perspective",
#   "use_when": "Create depth, shadows, aged patina"
# }
```

**Screen (Glow Logic)**:
```python
get_intentionality_explanation(blend_mode="screen")

# Returns:
# {
#   "physics": "light_emission",
#   "spatial_effect": "advances_spatially",
#   "why_it_works": "Lightening mimics glow and proximity",
#   "use_when": "Highlights, atmospheric light, ethereal effects"
# }
```

---

### Mask Treatment

**Hard Edge (Discrete Boundaries)**:
```python
get_intentionality_explanation(mask_treatment="hard_edge")

# Returns:
# {
#   "perceptual_quality": "discrete_boundary",
#   "why_it_works": "Sharp transitions match physical object edges",
#   "use_when": "Geometric forms, technical precision, clean cutouts"
# }
```

**Gradient Reveal (Narrative Transition)**:
```python
get_intentionality_explanation(mask_treatment="gradient_reveal")

# Returns:
# {
#   "perceptual_quality": "spatial_progression",
#   "why_it_works": "Directional fade suggests narrative transition",
#   "use_when": "Time passage, depth fog, focus falloff"
# }
```

---

## Advanced Techniques

### Custom Layer Stack Creation

```python
# Build completely custom stack
custom_layers = [
    {
        "position": "atmospheric",
        "content_description": "ambient_fog",
        "opacity": 0.12,
        "blend_mode": "multiply",
        "mask_treatment": "soft_feather",
        "relationship": "aligned"
    },
    {
        "position": "base",
        "content_description": "primary_image",
        "opacity": 0.75,
        "blend_mode": "normal",
        "mask_treatment": "hard_edge",
        "relationship": "aligned"
    },
    {
        "position": "mid",
        "content_description": "texture_overlay",
        "opacity": 0.35,
        "blend_mode": "overlay",
        "mask_treatment": "textural_mask",
        "relationship": "aligned"
    },
    {
        "position": "top",
        "content_description": "highlight_glow",
        "opacity": 0.60,
        "blend_mode": "screen",
        "mask_treatment": "gradient_reveal",
        "relationship": "aligned"
    }
]

# Validate before using
validation = validate_layer_stack({"layers": custom_layers})

if validation["valid"]:
    result = compose_multi_domain_layers(
        layer_inputs=custom_layers,
        composition_strategy="coherent"
    )
```

---

### Progressive Reveal Strategy

```python
# Create stack that progressively reveals information
result = translate_layering_intent(
    intent="Progressive information disclosure",
    domain_vocabulary="architect",
    reveal_strategy="progressive_disclosure",
    layer_count=5
)

# Generates opacity sequence:
# Ghost (5-15%) → Reference (25-40%) → Dominant (70-85%) → Opaque (90-100%)

# Bottom layers whisper context
# Middle layers show supporting info
# Top layers state primary content
```

---

### Simultaneous Context Strategy

```python
# Create layers with equal weight for comparison
result = translate_layering_intent(
    intent="Compare two design options",
    domain_vocabulary="architect",
    reveal_strategy="simultaneous_context",
    layer_count=2
)

# Generates dialogue-range opacity (50-60%)
# Both layers have equal visual weight
# Viewer oscillates between options
# No clear hierarchy—deliberate ambiguity
```

---

### Validation-Driven Development

```python
# Create stack
layer_stack = translate_layering_intent(
    intent="Complex multi-layer composition",
    domain_vocabulary="collage_artist",
    reveal_strategy="hierarchical_emphasis",
    layer_count=8
)

# Validate
validation = validate_layer_stack(layer_stack)

# Check errors
if validation["errors"]:
    print("Errors:", validation["errors"])
    # Fix issues before proceeding

# Check warnings
if validation["warnings"]:
    print("Warnings:", validation["warnings"])
    # Review warnings, adjust if needed

# Only proceed if valid
if validation["valid"]:
    workflow = generate_comfyui_workflow(layer_stack)
```

---

## Best Practices

1. **Always validate** layer stacks before generating workflows
2. **Use domain vocabulary** when possible—it preserves intentionality
3. **Retrieve intentionality explanations** when learning new parameters
4. **Start with patterns** for common use cases
5. **Compose strategically**: Choose coherent/collage/depth based on aesthetic goals
6. **Respect categorical constraints**: Opacity bounds, stack ordering, blend compatibility
7. **Test with small layer counts** (2-4) before scaling up
8. **Document intentionality** when creating custom stacks

---

## Troubleshooting

### Issue: Layers not visible

**Check**:
- Opacity too low? (< 5% is imperceptible)
- Blend mode appropriate? (difference at low opacity is invisible)
- Stack position occluded? (base layers behind opaque top layers)

**Solution**:
```python
# Get intentionality explanation
explanation = get_intentionality_explanation(
    opacity=your_opacity,
    blend_mode=your_blend
)
# Review "why_it_works" and "use_when"
```

---

### Issue: Validation warnings about layer count

**Warning**: "Layer count exceeds 20 (practical limit for visual clarity)"

**Cause**: Too many layers create visual chaos

**Solution**:
- Reduce layer count
- Merge similar layers
- Use lower opacity for less important layers
- Consider if all layers are necessary

---

### Issue: Composition doesn't match intent

**Check**:
- Correct composition strategy? (coherent vs collage vs depth_focused)
- Appropriate reveal strategy? (progressive vs simultaneous vs hierarchical)
- Domain vocabulary matches use case?

**Solution**:
```python
# Try different strategies
for strategy in ["coherent", "collage", "depth_focused"]:
    result = compose_multi_domain_layers(
        layer_inputs=your_layers,
        composition_strategy=strategy
    )
    # Review which preserves intent best
```

---

## Summary

The Layering Visual Vocabulary server provides:
- **Domain translation**: Expert vocabulary → visual parameters
- **Categorical rigor**: Morphisms preserve semantic relationships
- **Intentionality reasoning**: Every choice has perceptual justification
- **Multi-domain composition**: Master compositor for Lushy ecosystem
- **Academic reproducibility**: Systematic, documented, testable

Use this guide as a reference while developing compositions that preserve domain expertise through mathematically rigorous visual encoding.
