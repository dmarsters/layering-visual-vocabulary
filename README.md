# Layering Visual Vocabulary MCP Server

## Overview

Master compositor for the Lushy epistemological infrastructure system. Translates domain-specific layering vocabulary (architecture, printmaking, cartography, photography, motion design, collage) into visual parameters using category theory and olog frameworks.

## Three-Layer Olog Architecture

### Layer 1: Categorical Structure
- **Types**: Opacity ranges, blend modes, stack positions, mask treatments, layer relationships
- **Morphisms**: Opacity→hierarchy, blend→depth, stack→narrative, mask→reveal, relationship→coherence
- **Compositional Patterns**: Pre-configured stacks for common domain use cases
- **File**: `layering_olog_layer1_categorical.yaml`

### Layer 2: Intentionality Principles
- **Opacity Semantics**: Why transparency levels create specific meanings
- **Blend Mode Physics**: Mathematical operations creating spatial illusions
- **Stack Position Narrative**: Why vertical order creates temporal sequence
- **Mask Treatment Semantics**: How edge quality affects perception
- **File**: `layering_olog_layer2_intentionality.yaml`

### Layer 3: MCP Server Implementation
- **Tools**: Domain translation, pattern retrieval, multi-domain composition, validation
- **Integration**: Accepts outputs from other Lushy domain servers
- **Output**: ComfyUI workflow generation with proper blend modes, opacity, masks
- **File**: `layering_visual_vocabulary_server.py`

## Installation

### Local Development

```bash
# Clone repository
git clone https://github.com/dmarsters/layering-visual-vocabulary.git
cd layering-visual-vocabulary

# Install dependencies
pip install -e .

# Run server locally
python layering_visual_vocabulary_server.py
```

### FastMCP Cloud Deployment

**Critical deployment pattern for FastMCP Cloud:**

1. **Use fastmcp>=0.1.0** (not mcp SDK)
2. **Single-file server.py** (no nested imports)
3. **Flat structure** avoiding complex import chains
4. **Entry point format**: `module:server_instance_name`

```bash
# Ensure single-file structure
cp layering_visual_vocabulary_server.py server.py

# Deploy to FastMCP Cloud
fastmcp deploy

# Configure entrypoint in FastMCP dashboard:
# Entry point: server:mcp
# Runtime: Python
```

## MCP Tools

### 1. translate_layering_intent

Translate domain-specific vocabulary into layer parameters.

```python
{
  "intent": "architectural site analysis",
  "domain_vocabulary": "architect",
  "reveal_strategy": "progressive_disclosure",
  "layer_count": 4
}
```

**Returns**: Layer stack with opacity, blend modes, stack positions, masks

### 2. get_compositional_pattern

Retrieve pre-configured patterns for common use cases.

```python
{
  "pattern_name": "architectural_site_analysis"
}
```

**Available patterns**:
- `architectural_site_analysis`
- `printmaking_overprint`
- `photographic_double_exposure`
- `cartographic_thematic_overlay`
- `collage_fragmentation`
- `motion_design_comp_stack`

### 3. translate_domain_term

Translate specific domain vocabulary terms.

```python
{
  "domain": "printmaker",
  "term": "overprint"
}
```

**Domain vocabularies**:
- `architect`: site_context, program_overlay, circulation_diagram
- `printmaker`: key_plate, overprint, ghost_impression
- `cartographer`: base_map, thematic_overlay, hillshade
- `photographer`: double_exposure, texture_overlay, vignette

### 4. compose_multi_domain_layers

Master compositor integrating outputs from multiple Lushy servers.

```python
{
  "layer_inputs": [
    {"content_description": "heraldic_blazon", "opacity": 0.8, ...},
    {"content_description": "jazz_structure", "opacity": 0.6, ...},
    {"content_description": "grid_composition", "opacity": 1.0, ...}
  ],
  "composition_strategy": "coherent"
}
```

**Strategies**:
- `coherent`: Unified, hierarchical composition
- `collage`: Fragmented, offset, rotated layers
- `depth_focused`: Atmospheric perspective adjustments

### 5. validate_layer_stack

Validate against categorical constraints.

```python
{
  "layer_stack": { ... }
}
```

**Returns**: Validation errors, warnings, layer count

### 6. generate_comfyui_workflow

Generate ComfyUI workflow JSON from layer stack.

```python
{
  "layer_stack": { ... },
  "image_width": 1024,
  "image_height": 1024
}
```

### 7. get_intentionality_explanation

Explain WHY specific layer parameters work.

```python
{
  "opacity": 0.35,
  "blend_mode": "multiply",
  "mask_treatment": "soft_feather"
}
```

**Returns**: Perceptual mechanisms, cognitive effects, sensory principles

## Usage Examples

### Example 1: Architect Site Analysis

```python
result = translate_layering_intent(
    intent="Show existing aerial photo with proposed program overlay",
    domain_vocabulary="architect",
    reveal_strategy="progressive_disclosure",
    layer_count=4
)

# Result:
# - Base: aerial_photograph (60% opacity, normal blend)
# - Mid: property_boundaries (70% opacity, multiply blend)
# - Top: program_zones (50% opacity, screen blend)
# - Floating: labels (100% opacity, normal blend)
```

### Example 2: Printmaker Color Separation

```python
result = get_compositional_pattern(
    pattern_name="printmaking_overprint"
)

# Result:
# - Base: key_plate (100% opacity, hard edge)
# - Mid: color_layer_1 (40% opacity, multiply, textural mask)
# - Mid: color_layer_2 (30% opacity, multiply, textural mask)
```

### Example 3: Multi-Domain Composition

```python
# Combine outputs from heraldry, jazz, and grid servers
result = compose_multi_domain_layers(
    layer_inputs=[
        {
            "content_description": "heraldic_blazon_output",
            "position": "base",
            "opacity": 0.80,
            "blend_mode": "normal"
        },
        {
            "content_description": "jazz_improvisation_structure",
            "position": "mid",
            "opacity": 0.60,
            "blend_mode": "screen"
        },
        {
            "content_description": "grid_composition",
            "position": "top",
            "opacity": 1.00,
            "blend_mode": "normal"
        }
    ],
    composition_strategy="coherent"
)
```

## Functor Composition Modes

### Coherent Flow
**Sequence**: Cropping → Grid → Layering  
**Intentionality**: Establish boundaries, organize within, then stack  
**Result**: Unified coherent composition

### Collage Flow
**Sequence**: Grid → Cropping → Layering  
**Intentionality**: Organize, fragment, then stack pieces  
**Result**: Fragmented collage composition

### Depth Flow
**Sequence**: Layering → Cropping → Grid  
**Intentionality**: Establish depth, crop for focus, organize final  
**Result**: Depth-focused composition

## Domain Vocabulary Mappings

### Architect
- **site_context**: 40% opacity, multiply blend, base position
- **program_overlay**: 60% opacity, screen blend, mid position
- **circulation_diagram**: 80% opacity, normal blend, top position

### Printmaker
- **key_plate**: 100% opacity, normal blend, base position, hard edge
- **overprint**: 40% opacity, multiply blend, textural mask
- **ghost_impression**: 15% opacity, multiply blend, atmospheric position

### Cartographer
- **base_map**: 80% opacity, normal blend, hard edge
- **thematic_overlay**: 60% opacity, screen blend, data-driven mask
- **hillshade**: 20% opacity, multiply blend, atmospheric position

### Photographer
- **double_exposure**: 50% opacity, screen blend, soft feather
- **texture_overlay**: 30% opacity, overlay blend, textural mask
- **vignette**: 40% opacity, multiply blend, gradient reveal

## Categorical Constraints

### Opacity Bounds
- **Rule**: 0.0 ≤ opacity ≤ 1.0
- **Enforcement**: Hard constraint

### Stack Ordering
- **Rule**: Atmospheric (z=0) → Base (z=1) → Mid (z=2) → Top (z=3) → Floating (z=4)
- **Enforcement**: Soft constraint with warnings

### Blend Compatibility
- **Example**: Difference blend at 5% opacity is imperceptible
- **Enforcement**: Contextual validation

### Layer Count
- **Rule**: 2 ≤ layer_count ≤ 20
- **Rationale**: Too few = no layering benefit, too many = visual chaos

## Integration with Lushy Ecosystem

This server acts as the **master compositor** for all Lushy domain servers:
- Heraldic Blazonry
- Jazz Improvisation Structure
- Grid Composition
- Cropping Vocabulary
- Cocktail Aesthetics
- Pottery Glazing Chemistry
- Japanese Garden Design
- Sitcom Character Styles

**Any domain server output can be a layer input**, enabling categorical composition across aesthetic domains.

## Intentionality Principles

### Opacity Semantics
- **Ghost (5-15%)**: Subliminal context without cognitive load
- **Reference (25-40%)**: Foundation information, hierarchically subordinate
- **Dialogue (50-60%)**: Equal weight creates perceptual oscillation
- **Dominant (70-85%)**: Clear primary reading with context awareness
- **Opaque (90-100%)**: Complete visual authority

### Blend Mode Physics
- **Multiply**: Light absorption, recedes spatially (shadow logic)
- **Screen**: Light emission, advances spatially (glow logic)
- **Overlay**: Surface quality, maintains plane (texture logic)
- **Difference**: Contrast inversion, cognitive dissonance (disruption logic)

### Stack Position Narrative
- **Atmospheric (z=0)**: Environmental context, lowest priority
- **Base (z=1)**: Foundation, substrate
- **Mid (z=2)**: Supporting content
- **Top (z=3)**: Primary emphasis, first perceived
- **Floating (z=4)**: Meta-information, interface level

### Mask Treatment
- **Hard Edge**: Discrete object boundaries, geometric precision
- **Soft Feather**: Natural integration, organic blend
- **Gradient Reveal**: Directional narrative, spatial progression
- **Textural Mask**: Material quality, craft aesthetic

## Academic Reproducibility

The three-layer olog framework provides:
1. **Categorical precision**: Morphisms preserve semantic relationships
2. **Domain expertise**: Expert vocabulary directly translates to parameters
3. **Intentionality reasoning**: Every choice has explicit perceptual justification
4. **Compositional rigor**: Layering functors compose mathematically

This enables **reproducible intention transfer** across aesthetic domains while maintaining both precision and usability.

## Testing

```bash
# Run test suite
pytest tests/

# Test coverage
pytest --cov=layering_visual_vocabulary tests/
```

## Contributing

Contributions welcome! Please ensure:
- New domain vocabularies include intentionality explanations
- Compositional patterns have clear use cases
- Test coverage for new tools
- Documentation of categorical constraints

## License

MIT License

## Citation

If using this server for academic work, please cite:

```
Marsters, D. (2025). Layering Visual Vocabulary: Category-Theoretic 
Translation of Domain Expertise to Visual Parameters. 
Lushy Epistemological Infrastructure Project.
```

## Contact

- GitHub: [@dmarsters](https://github.com/dmarsters)
- Project: Lushy Epistemological Infrastructure
- Related Servers: heraldic-blazonry, jazz-improvisation, grid-composition

## Acknowledgments

Built on FastMCP framework with category theory foundations from David Spivak's olog research. Part of the broader Lushy project enabling cognitive leverage for domain experts through mathematically rigorous visual encoding.
