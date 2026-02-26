# Layering Visual Vocabulary - System Architecture

## Three-Layer Olog Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                    LAYER 1: CATEGORICAL STRUCTURE                │
│                    (layering_olog_layer1_categorical.yaml)       │
├─────────────────────────────────────────────────────────────────┤
│                                                                   │
│  TYPES (Objects):                                                │
│  ┌─────────────────┐  ┌────────────────┐  ┌──────────────────┐ │
│  │ Opacity Ranges  │  │  Blend Modes   │  │ Stack Positions  │ │
│  ├─────────────────┤  ├────────────────┤  ├──────────────────┤ │
│  │ • Ghost 5-15%   │  │ • Multiply     │  │ • Atmospheric z=0│ │
│  │ • Reference 25% │  │ • Screen       │  │ • Base z=1       │ │
│  │ • Dialogue 50%  │  │ • Overlay      │  │ • Mid z=2        │ │
│  │ • Dominant 70%  │  │ • Difference   │  │ • Top z=3        │ │
│  │ • Opaque 90%    │  │ • Normal       │  │ • Floating z=4   │ │
│  └─────────────────┘  └────────────────┘  └──────────────────┘ │
│                                                                   │
│  ┌──────────────────┐  ┌─────────────────────────────────────┐  │
│  │ Mask Treatments  │  │   Layer Relationships               │  │
│  ├──────────────────┤  ├─────────────────────────────────────┤  │
│  │ • Hard Edge      │  │ • Aligned (perfect registration)    │  │
│  │ • Soft Feather   │  │ • Offset (spatial displacement)     │  │
│  │ • Gradient       │  │ • Rotated (angular disruption)      │  │
│  │ • Textural       │  │ • Scaled (size hierarchy)           │  │
│  │ • Data Driven    │  │ • Temporal Sequence (animated)      │  │
│  └──────────────────┘  └─────────────────────────────────────┘  │
│                                                                   │
│  MORPHISMS (Arrows):                                             │
│  • opacity → hierarchy (higher opacity = higher visual weight)   │
│  • blend → depth (multiply recedes, screen advances)             │
│  • stack → narrative (top layers read first)                     │
│  • mask → reveal (hard = discrete, soft = integrated)            │
│  • relationship → coherence (aligned = unity, offset = disruption)│
│                                                                   │
└─────────────────────────────────────────────────────────────────┘
                                 ▼
┌─────────────────────────────────────────────────────────────────┐
│                 LAYER 2: INTENTIONALITY PRINCIPLES               │
│                 (layering_olog_layer2_intentionality.yaml)       │
├─────────────────────────────────────────────────────────────────┤
│                                                                   │
│  WHY Opacity Semantics Work:                                     │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │ Ghost (5-15%): Below sustained attention threshold       │   │
│  │ → Creates subliminal context without cognitive load      │   │
│  │                                                           │   │
│  │ Dialogue (50-60%): Equal weight creates oscillation      │   │
│  │ → Ambiguous hierarchy forces active engagement           │   │
│  └──────────────────────────────────────────────────────────┘   │
│                                                                   │
│  WHY Blend Mode Physics Work:                                    │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │ Multiply = Light Absorption → Recedes Spatially          │   │
│  │ • Darkening mimics atmospheric perspective               │   │
│  │ • Brain evolved to read "darker = farther"               │   │
│  │                                                           │   │
│  │ Screen = Light Emission → Advances Spatially             │   │
│  │ • Lightening mimics glow/proximity                       │   │
│  │ • Brain reads "brighter = closer"                        │   │
│  └──────────────────────────────────────────────────────────┘   │
│                                                                   │
│  WHY Mask Treatments Work:                                       │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │ Hard Edge: Sharp transitions = object boundaries         │   │
│  │ • Edge detection neurons fire strongly                   │   │
│  │                                                           │   │
│  │ Gradient Reveal: Directional fade = narrative            │   │
│  │ • Brain reads gradients as motion/progression            │   │
│  └──────────────────────────────────────────────────────────┘   │
│                                                                   │
└─────────────────────────────────────────────────────────────────┘
                                 ▼
┌─────────────────────────────────────────────────────────────────┐
│                  LAYER 3: MCP SERVER IMPLEMENTATION              │
│                  (layering_visual_vocabulary_server.py)          │
├─────────────────────────────────────────────────────────────────┤
│                                                                   │
│  @mcp.tool() Functions:                                          │
│                                                                   │
│  1. translate_layering_intent()                                  │
│     Domain vocabulary + intent → layer parameters                │
│                                                                   │
│  2. get_compositional_pattern()                                  │
│     Pattern name → pre-configured layer stack                    │
│                                                                   │
│  3. translate_domain_term()                                      │
│     Domain + term → specific layer parameters                    │
│                                                                   │
│  4. compose_multi_domain_layers() ⭐ MASTER COMPOSITOR            │
│     Multiple layer inputs → unified composition                  │
│                                                                   │
│  5. validate_layer_stack()                                       │
│     Layer stack → validation results (errors/warnings)           │
│                                                                   │
│  6. generate_comfyui_workflow()                                  │
│     Layer stack → ComfyUI workflow JSON                          │
│                                                                   │
│  7. get_intentionality_explanation()                             │
│     Parameters → WHY they work (Layer 2 access)                  │
│                                                                   │
└─────────────────────────────────────────────────────────────────┘
```

## Domain Vocabulary Mapping

```
┌─────────────────────────────────────────────────────────────────────┐
│                         DOMAIN EXPERTS                               │
├─────────────┬─────────────┬──────────────┬──────────────┬───────────┤
│  Architect  │ Printmaker  │ Cartographer │ Photographer │  Collage  │
└─────┬───────┴──────┬──────┴───────┬──────┴───────┬──────┴─────┬─────┘
      │              │              │              │            │
      ▼              ▼              ▼              ▼            ▼
┌─────────────┬──────────────┬──────────────┬─────────────┬───────────┐
│site_context │  key_plate   │  base_map    │double_      │ fragment  │
│program      │  overprint   │  thematic    │exposure     │ weighted  │
│circulation  │  ghost_      │  hillshade   │texture      │ reveal    │
│             │  impression  │              │vignette     │           │
└─────┬───────┴──────┬───────┴──────┬───────┴──────┬──────┴─────┬─────┘
      │              │              │              │            │
      ▼              ▼              ▼              ▼            ▼
┌─────────────────────────────────────────────────────────────────────┐
│              LAYERING MCP SERVER (translate_domain_term)             │
└─────────────────────────────┬───────────────────────────────────────┘
                              ▼
┌─────────────────────────────────────────────────────────────────────┐
│                     LAYER SPECIFICATIONS                             │
│  {                                                                   │
│    "position": "base",                                               │
│    "opacity": 0.40,                                                  │
│    "blend_mode": "multiply",                                         │
│    "mask_treatment": "soft_feather",                                 │
│    "relationship": "aligned"                                         │
│  }                                                                   │
└─────────────────────────────────────────────────────────────────────┘
```

## Multi-Domain Composition Flow

```
┌─────────────┐  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐
│  Heraldic   │  │    Jazz     │  │    Grid     │  │  Cropping   │
│  Blazonry   │  │Improvisation│  │ Composition │  │ Vocabulary  │
│   Server    │  │   Server    │  │   Server    │  │   Server    │
└──────┬──────┘  └──────┬──────┘  └──────┬──────┘  └──────┬──────┘
       │                │                │                │
       │ Layer Spec     │ Layer Spec     │ Layer Spec     │ Layer Spec
       ▼                ▼                ▼                ▼
┌───────────────────────────────────────────────────────────────────┐
│                  LAYERING SERVER (Master Compositor)               │
│                  compose_multi_domain_layers()                     │
├───────────────────────────────────────────────────────────────────┤
│                                                                     │
│  Composition Strategies:                                           │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────────────┐       │
│  │  Coherent   │  │   Collage   │  │  Depth Focused      │       │
│  ├─────────────┤  ├─────────────┤  ├─────────────────────┤       │
│  │ • Aligned   │  │ • Offset    │  │ • Atmospheric adj   │       │
│  │ • Preserve  │  │ • Rotate    │  │ • Z-position aware  │       │
│  │   order     │  │ • Fragment  │  │ • Blend for depth   │       │
│  └─────────────┘  └─────────────┘  └─────────────────────┘       │
│                                                                     │
└───────────────────────────┬───────────────────────────────────────┘
                            ▼
┌───────────────────────────────────────────────────────────────────┐
│                    UNIFIED LAYER STACK                             │
│                                                                     │
│  Floating (z=4): Interface elements                                │
│  Top (z=3):      Primary content                                   │
│  Mid (z=2):      Supporting layers                                 │
│  Base (z=1):     Foundation                                        │
│  Atmospheric (z=0): Environmental context                          │
│                                                                     │
└───────────────────────────┬───────────────────────────────────────┘
                            ▼
┌───────────────────────────────────────────────────────────────────┐
│              generate_comfyui_workflow()                           │
└───────────────────────────┬───────────────────────────────────────┘
                            ▼
┌───────────────────────────────────────────────────────────────────┐
│                    ComfyUI WORKFLOW JSON                           │
│  • LoadImage nodes                                                 │
│  • ImageOpacity nodes                                              │
│  • ImageBlend nodes (multiply, screen, overlay, etc.)              │
│  • FeatherMask nodes                                               │
│  • Stack order connections                                         │
└───────────────────────────┬───────────────────────────────────────┘
                            ▼
                    FINAL IMAGE OUTPUT
```

## Functor Composition (Order Matters!)

```
COHERENT FLOW: Crop → Grid → Layer
────────────────────────────────────
┌─────────┐      ┌─────────┐      ┌─────────┐
│ Cropping│ ───▶ │  Grid   │ ───▶ │Layering │
│  Server │      │ Server  │      │ Server  │
└─────────┘      └─────────┘      └─────────┘
Establish        Organize         Stack
boundaries       within           results
                                     │
                                     ▼
                            Unified, Hierarchical
                                Composition


COLLAGE FLOW: Grid → Crop → Layer
──────────────────────────────────
┌─────────┐      ┌─────────┐      ┌─────────┐
│  Grid   │ ───▶ │ Cropping│ ───▶ │Layering │
│ Server  │      │  Server │      │ Server  │
└─────────┘      └─────────┘      └─────────┘
Create           Fragment         Stack
structure        structure        pieces
                                     │
                                     ▼
                            Fragmented, Energetic
                                Composition


DEPTH FLOW: Layer → Crop → Grid
────────────────────────────────
┌─────────┐      ┌─────────┐      ┌─────────┐
│Layering │ ───▶ │ Cropping│ ───▶ │  Grid   │
│ Server  │      │  Server │      │ Server  │
└─────────┘      └─────────┘      └─────────┘
Establish        Crop each        Organize
depth            plane            planes
                                     │
                                     ▼
                            Atmospheric, Spatial
                                Composition


⚠️  CRITICAL: These are NOT commutative!
    Grid → Crop → Layer ≠ Crop → Grid → Layer
    Same components, DIFFERENT aesthetic results
    This proves categorical structure in practice!
```

## Categorical Morphism Preservation

```
MORPHISM: opacity → hierarchy
──────────────────────────────

Input Domain (Opacity):                Output Codomain (Hierarchy):
┌─────────────────┐                    ┌─────────────────┐
│ Ghost (10%)     │ ───────────────▶   │ Lowest priority │
│ Reference (35%) │ ───────────────▶   │ Low priority    │
│ Dialogue (55%)  │ ───────────────▶   │ Equal weight    │
│ Dominant (75%)  │ ───────────────▶   │ High priority   │
│ Opaque (95%)    │ ───────────────▶   │ Highest priority│
└─────────────────┘                    └─────────────────┘

Property Preserved: Higher opacity → Higher visual weight (monotonic)


MORPHISM: blend → depth
────────────────────────

Input Domain (Blend):                  Output Codomain (Spatial Depth):
┌─────────────────┐                    ┌─────────────────┐
│ Multiply        │ ───────────────▶   │ Recedes back    │
│ Screen          │ ───────────────▶   │ Advances forward│
│ Overlay         │ ───────────────▶   │ Maintains plane │
│ Difference      │ ───────────────▶   │ Flattens        │
│ Normal          │ ───────────────▶   │ Clear hierarchy │
└─────────────────┘                    └─────────────────┘

Property Preserved: Physical light behavior → Perceived spatial position
```

## Data Flow: Domain Expert to Final Image

```
1. DOMAIN EXPERT                      2. LAYER 1 CATEGORICAL
   ┌──────────────┐                     ┌──────────────────┐
   │"site_context"│────────────────────▶│ opacity: 0.40    │
   │ (Architect)  │  translate_domain  │ blend: multiply  │
   └──────────────┘      _term()        │ position: base   │
                                        │ mask: soft_feather│
                                        └─────────┬────────┘
                                                  │
3. LAYER 2 INTENTIONALITY             ◀───────────┘
   ┌────────────────────────────────────────────┐
   │ WHY multiply blend:                        │
   │ "Darkening mimics atmospheric perspective, │
   │  brain reads as spatial recession"         │
   └─────────────────────────┬──────────────────┘
                             │
4. MCP SERVER                ▼
   ┌────────────────────────────────────────────┐
   │ compose_multi_domain_layers()              │
   │ • Validate constraints                     │
   │ • Apply composition strategy               │
   │ • Generate layer stack                     │
   └─────────────────────────┬──────────────────┘
                             │
5. COMFYUI WORKFLOW          ▼
   ┌────────────────────────────────────────────┐
   │ {                                          │
   │   "nodes": [                               │
   │     {"type": "LoadImage", ...},            │
   │     {"type": "ImageOpacity", "opacity": 0.4},│
   │     {"type": "ImageBlend", "mode": "multiply"}│
   │   ]                                        │
   │ }                                          │
   └─────────────────────────┬──────────────────┘
                             │
6. FINAL IMAGE               ▼
   ┌────────────────────────────────────────────┐
   │                                            │
   │    [Visual composition with site context   │
   │     receding spatially due to multiply     │
   │     blend, preserving architect's intent]  │
   │                                            │
   └────────────────────────────────────────────┘
```

## Integration with Lushy Ecosystem

```
                    ┌─────────────────────────────────┐
                    │  LAYERING VISUAL VOCABULARY     │
                    │    (Master Compositor)          │
                    └────────────┬────────────────────┘
                                 │
        ┌────────────────────────┼────────────────────────┐
        │                        │                        │
        ▼                        ▼                        ▼
┌───────────────┐      ┌─────────────────┐      ┌───────────────┐
│   Heraldic    │      │      Jazz       │      │     Grid      │
│   Blazonry    │      │  Improvisation  │      │  Composition  │
└───────────────┘      └─────────────────┘      └───────────────┘
        │                        │                        │
        ▼                        ▼                        ▼
┌───────────────┐      ┌─────────────────┐      ┌───────────────┐
│   Cocktail    │      │    Pottery      │      │   Japanese    │
│  Aesthetics   │      │    Glazing      │      │Garden Design  │
└───────────────┘      └─────────────────┘      └───────────────┘
        │                        │                        │
        ▼                        ▼                        ▼
┌───────────────┐      ┌─────────────────┐      ┌───────────────┐
│    Sitcom     │      │    Cropping     │      │ Information   │
│Character Styles│      │   Vocabulary    │      │Design Compiler│
└───────────────┘      └─────────────────┘      └───────────────┘

ALL servers output layer specifications that feed into Layering Server
Layering Server orchestrates composition and generates final workflows
This is the INTEGRATION LAYER for the entire Lushy ecosystem!
```

---

**System Architecture Complete!**
All components work together to translate domain expertise into visual parameters while preserving semantic intent through categorical composition.
