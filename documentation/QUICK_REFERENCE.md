# Layering Visual Vocabulary - Quick Reference Card

## Common Operations

### Get Pre-configured Pattern
```python
result = get_compositional_pattern("architectural_site_analysis")
# Or: printmaking_overprint, photographic_double_exposure, etc.
```

### Translate Domain Term
```python
result = translate_domain_term(
    domain="architect",  # or printmaker, cartographer, photographer
    term="site_context"  # domain-specific vocabulary
)
```

### Create Custom Intent
```python
result = translate_layering_intent(
    intent="Show site with proposed program",
    domain_vocabulary="architect",
    reveal_strategy="progressive_disclosure",  # or simultaneous_context, hierarchical_emphasis
    layer_count=4
)
```

### Compose Multi-Domain Layers
```python
result = compose_multi_domain_layers(
    layer_inputs=[heraldry_output, jazz_output, grid_output],
    composition_strategy="coherent"  # or collage, depth_focused
)
```

### Validate Before Using
```python
validation = validate_layer_stack(layer_stack)
if validation["valid"]:
    workflow = generate_comfyui_workflow(layer_stack)
```

### Get Intentionality Explanation
```python
explanation = get_intentionality_explanation(
    opacity=0.35,
    blend_mode="multiply",
    mask_treatment="soft_feather"
)
```

---

## Opacity Quick Reference

| Range | % | Use When | Effect |
|-------|---|----------|--------|
| Ghost | 5-15 | Subtle context | Subliminal awareness |
| Reference | 25-40 | Supporting info | Present but subordinate |
| Dialogue | 50-60 | Equal weight | Oscillating attention |
| Dominant | 70-85 | Primary content | Clear hierarchy |
| Opaque | 90-100 | Complete coverage | Total authority |

---

## Blend Mode Quick Reference

| Mode | Physics | Spatial | Use For |
|------|---------|---------|---------|
| Multiply | Light absorption | Recedes | Shadows, depth, aged patina |
| Screen | Light emission | Advances | Glow, highlights, ethereal |
| Overlay | Surface quality | Maintains | Texture, grain, material |
| Difference | Contrast invert | Flattens | Glitch, disruption, psychedelic |
| Normal | Physical stack | Hierarchy | Clean separation, clear layers |

---

## Stack Position Quick Reference

| Position | Z | Reading Order | Use For |
|----------|---|---------------|---------|
| Atmospheric | 0 | Last/contextual | Ambient, environmental |
| Base | 1 | Foundation | Primary imagery, substrate |
| Mid | 2 | Secondary | Supporting content |
| Top | 3 | First/primary | Key information, focus |
| Floating | 4 | Meta/outside | Labels, legends, interface |

---

## Mask Treatment Quick Reference

| Treatment | Edge | Use For |
|-----------|------|---------|
| Hard Edge | Sharp cutoff | Geometric, technical, clean cutouts |
| Soft Feather | Gradual transition | Photographic, organic blend |
| Gradient Reveal | Directional fade | Time passage, depth fog, narrative |
| Textural Mask | Irregular organic | Craft aesthetic, material quality |
| Data Driven | Value threshold | Luminosity masks, data viz |

---

## Domain Vocabulary Quick Reference

### Architect
| Term | Opacity | Blend | Position | Mask |
|------|---------|-------|----------|------|
| site_context | 40% | multiply | base | soft feather |
| program_overlay | 60% | screen | mid | gradient |
| circulation_diagram | 80% | normal | top | hard edge |

### Printmaker
| Term | Opacity | Blend | Position | Mask |
|------|---------|-------|----------|------|
| key_plate | 100% | normal | base | hard edge |
| overprint | 40% | multiply | mid | textural |
| ghost_impression | 15% | multiply | atmospheric | soft feather |

### Cartographer
| Term | Opacity | Blend | Position | Mask |
|------|---------|-------|----------|------|
| base_map | 80% | normal | base | hard edge |
| thematic_overlay | 60% | screen | mid | data driven |
| hillshade | 20% | multiply | atmospheric | soft feather |

### Photographer
| Term | Opacity | Blend | Position | Mask |
|------|---------|-------|----------|------|
| double_exposure | 50% | screen | mid | soft feather |
| texture_overlay | 30% | overlay | top | textural |
| vignette | 40% | multiply | top | gradient |

---

## Composition Strategies

### Coherent
- **Use**: Unified, hierarchical composition
- **Effect**: Layers aligned, clear reading order
- **Example**: Professional presentation, technical documentation

### Collage
- **Use**: Fragmented, energetic composition
- **Effect**: Layers offset/rotated, spatial disruption
- **Example**: Avant-garde art, punk aesthetic, disrupted narrative

### Depth Focused
- **Use**: Atmospheric, spatial composition
- **Effect**: Opacity adjusted by z-position, atmospheric perspective
- **Example**: Cinematic depth, environmental scenes

---

## Reveal Strategies

### Progressive Disclosure
- **Effect**: Ghost → Reference → Dominant → Opaque
- **Use**: Information hierarchy, guided attention
- **Example**: Educational materials, step-by-step reveals

### Simultaneous Context
- **Effect**: All layers at dialogue range (50-60%)
- **Use**: Comparison, equal weight
- **Example**: Before/after, option comparison, temporal collapse

### Hierarchical Emphasis
- **Effect**: Reference → Dominant → Opaque
- **Use**: Clear priority, focused attention
- **Example**: Marketing, editorial, strong focal point

---

## Functor Composition Orders

### Crop → Grid → Layer (Coherent)
1. Establish boundaries (crop aspect, placement)
2. Organize within boundaries (grid cells)
3. Stack results (layer with alignment)
**Result**: Unified, readable

### Grid → Crop → Layer (Collage)
1. Create structure (grid layout)
2. Fragment structure (crop across cells)
3. Stack fragments (layer with offsets)
**Result**: Fragmented, energetic

### Layer → Crop → Grid (Depth)
1. Establish depth (layer stack)
2. Crop each plane (focus on depth)
3. Organize planes (grid within each)
**Result**: Atmospheric, dimensional

---

## Validation Checklist

✅ Layer count between 2-10 (optimal)  
✅ All opacities in [0.0, 1.0]  
✅ Stack positions unique (soft constraint)  
✅ Blend modes appropriate for opacity  
✅ Mask treatments match intent  

**Run validation**:
```python
validation = validate_layer_stack(layer_stack)
print(f"Valid: {validation['valid']}")
print(f"Errors: {validation['errors']}")
print(f"Warnings: {validation['warnings']}")
```

---

## Common Workflows

### 1. Domain Expert → ComfyUI
```python
# Step 1: Translate intent
layers = translate_layering_intent(
    intent="Architectural site analysis",
    domain_vocabulary="architect",
    reveal_strategy="progressive_disclosure",
    layer_count=4
)

# Step 2: Validate
validation = validate_layer_stack(layers)

# Step 3: Generate workflow
if validation["valid"]:
    workflow = generate_comfyui_workflow(layers)
```

### 2. Multi-Domain Integration
```python
# Get outputs from various servers
heraldry = {...}
jazz = {...}
grid = {...}

# Compose
composed = compose_multi_domain_layers(
    layer_inputs=[heraldry, jazz, grid],
    composition_strategy="coherent"
)

# Validate & generate
validation = validate_layer_stack(composed)
workflow = generate_comfyui_workflow(composed)
```

### 3. Pattern + Customization
```python
# Start with pattern
base = get_compositional_pattern("printmaking_overprint")

# Customize specific layers
base["layers"][1]["opacity"] = 0.50  # Adjust color layer

# Validate
validation = validate_layer_stack(base)

# Generate
workflow = generate_comfyui_workflow(base)
```

---

## Intentionality Principles (Remember These!)

### Why Multiply Recedes
- Darkening mimics atmospheric perspective
- Brain evolved to read "darker = farther"
- Physical world: distant objects lose contrast

### Why Screen Advances
- Lightening mimics proximity/glow
- Brain reads "brighter = closer"
- Physical world: light sources brighten nearby areas

### Why Hard Edges Create Discrete Objects
- Sharp transitions = object boundaries
- Brain edge detection neurons fire strongly
- Matches physical world where objects have edges

### Why Gradient Masks Create Narrative
- Directional fade = progression
- Matches temporal/spatial experience
- Brain reads gradients as motion or change

---

## File Locations

- **Layer 1 Olog**: `layering_olog_layer1_categorical.yaml`
- **Layer 2 Intentionality**: `layering_olog_layer2_intentionality.yaml`
- **MCP Server**: `layering_visual_vocabulary_server.py`
- **Tests**: `test_layering_server.py`
- **Documentation**: `README.md`, `USAGE_GUIDE.md`, `PROJECT_SUMMARY.md`
- **Deployment**: `pyproject.toml`

---

## FastMCP Cloud Deployment

```bash
# 1. Copy to single-file structure
cp layering_visual_vocabulary_server.py server.py

# 2. Deploy
fastmcp deploy

# 3. Configure in dashboard
# Entry point: server:mcp
# Runtime: Python
```

---

## Testing

```bash
# Run all tests
pytest test_layering_server.py -v

# Run specific test class
pytest test_layering_server.py::TestTranslateLayeringIntent -v

# Run with coverage
pytest --cov=layering_visual_vocabulary test_layering_server.py
```

---

## Key Reminders

1. **Always validate** before generating workflows
2. **Use domain vocabulary** when possible (preserves intent)
3. **Check intentionality explanations** when learning
4. **Start with patterns** for common use cases
5. **Test strategies** (coherent vs collage vs depth)
6. **Layer count**: 2-4 optimal, 5-10 acceptable, 10+ warning
7. **Opacity**: <5% imperceptible, >95% effectively opaque
8. **Blend at low opacity**: Some modes (difference) invisible below 10%

---

## Integration Points

**This server accepts outputs from**:
- heraldic-blazonry
- jazz-improvisation
- cocktail-aesthetics
- pottery-glazing-chemistry
- japanese-garden-design
- sitcom-character-styles
- grid-composition (when built)
- cropping-vocabulary (when built)

**This server outputs to**:
- ComfyUI workflow JSON
- Any system that needs layer stack specifications

---

## Academic Value

- ✅ Categorical rigor (morphisms preserve semantics)
- ✅ Intentionality reasoning (WHY parameters work)
- ✅ Reproducible translation (same input → same output)
- ✅ Cross-domain composition (functors compose)
- ✅ Non-commutativity proof (order matters)
- ✅ Test coverage (validation framework)

---

**Keep this card handy for quick reference during development!**
