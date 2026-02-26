# Layering Visual Vocabulary - Enumeration Tools Guide

## Problem Solved ✅

**Before**: You had to know specific domain terms before querying them (blind lookups)  
**Now**: You can discover all available vocabularies, terms, and options systematically

---

## New Discovery Tools

### 1. `list_available_domains()`
**Purpose**: See all 6 domain vocabularies at once

**Example Prompt**:
```
Using the layering server, list all available domains. Show me what each domain offers.
```

**Returns**:
```json
{
  "domains": {
    "architect": {
      "name": "architect",
      "term_count": 3,
      "sample_terms": ["site_context", "program_overlay", "circulation_diagram"],
      "description": "Site analysis, program overlays, circulation diagrams"
    },
    "printmaker": { ... },
    "cartographer": { ... },
    "photographer": { ... },
    "motion_designer": { ... },
    "collage_artist": { ... }
  },
  "total_domains": 6
}
```

---

### 2. `list_domain_vocabulary(domain)`
**Purpose**: See ALL terms for a specific domain with parameter previews

**Example Prompts**:
```
List all architectural layering terms with their parameters
```
```
Show me the complete printmaker vocabulary
```
```
What layering terms does a cartographer use?
```

**Returns**:
```json
{
  "domain": "architect",
  "term_count": 3,
  "vocabulary": {
    "site_context": {
      "term": "site_context",
      "opacity": 0.40,
      "blend_mode": "multiply",
      "position": "base",
      "mask_treatment": "soft_feather",
      "description": "Existing site conditions that provide foundation"
    },
    "program_overlay": { ... },
    "circulation_diagram": { ... }
  }
}
```

---

### 3. `list_compositional_patterns()`
**Purpose**: See all 6 pre-configured patterns with previews

**Example Prompt**:
```
List all available compositional patterns. Show me what each one does.
```

**Returns**:
```json
{
  "patterns": {
    "architectural_site_analysis": {
      "name": "architectural_site_analysis",
      "domain": "architect",
      "layer_count": 4,
      "intentionality": "Show existing conditions with proposed program overlay",
      "sample_layers": [...]
    },
    "printmaking_overprint": { ... },
    "photographic_double_exposure": { ... },
    "cartographic_thematic_overlay": { ... },
    "collage_fragmentation": { ... },
    "motion_design_comp_stack": { ... }
  }
}
```

---

### 4. `list_opacity_ranges()`
**Purpose**: See all 5 opacity ranges with semantic meanings

**Example Prompt**:
```
Show me all opacity ranges and what they mean perceptually
```

**Returns**:
```json
{
  "opacity_ranges": {
    "ghost_layer": {
      "name": "ghost_layer",
      "range": [0.05, 0.15],
      "midpoint": 0.10,
      "semantic_meaning": "Subliminal context without cognitive load",
      "use_cases": ["watermarks", "subtle texture", "atmospheric depth"]
    },
    "reference_layer": { ... },
    "dialogue_layer": { ... },
    "dominant_layer": { ... },
    "opaque_layer": { ... }
  }
}
```

---

### 5. `list_blend_modes()`
**Purpose**: See all 7 blend modes with spatial effects

**Example Prompt**:
```
List all blend modes and their spatial depth effects
```

**Returns**:
```json
{
  "blend_modes": {
    "multiply": {
      "name": "multiply",
      "spatial_effect": "recedes_spatially",
      "physics": "Light absorption (darkening)",
      "use_cases": ["shadows", "depth", "aged patina", "watercolor overlay"]
    },
    "screen": { ... },
    "overlay": { ... }
  }
}
```

---

### 6. `list_stack_positions()`
**Purpose**: See all 5 stack positions with z-indices

**Example Prompt**:
```
Show me all stack positions and their reading order
```

**Returns**:
```json
{
  "stack_positions": {
    "atmospheric": {
      "name": "atmospheric",
      "z_index": 0,
      "narrative_role": "Environmental context",
      "reading_order": "Last perceived (contextual)"
    },
    "base": { ... },
    "mid": { ... },
    "top": { ... },
    "floating": { ... }
  }
}
```

---

### 7. `list_mask_treatments()`
**Purpose**: See all 5 mask treatments with edge qualities

**Example Prompt**:
```
List all mask treatments and when to use each
```

**Returns**:
```json
{
  "mask_treatments": {
    "hard_edge": {
      "name": "hard_edge",
      "feather_radius": 0,
      "edge_quality": "Sharp cutoff (discrete boundary)",
      "use_cases": ["geometric shapes", "clean cutouts", "graphic design", "technical diagrams"]
    },
    "soft_feather": { ... },
    "gradient_reveal": { ... }
  }
}
```

---

## Complete Discovery Workflow

### Step 1: Discover Domains
```
List all available domains in the layering server
```

### Step 2: Explore Domain Vocabulary
```
Show me all architectural layering terms
```

### Step 3: Get Specific Term Details
```
Translate the architect term "site_context" into visual parameters
```

### Step 4: See Pre-configured Patterns
```
List all compositional patterns
```

### Step 5: Get Pattern Details
```
Show me the architectural site analysis pattern
```

### Step 6: Understand Taxonomy
```
List all opacity ranges with their meanings
List all blend modes with their effects
List all stack positions
List all mask treatments
```

---

## Example Conversation Flows

### Flow 1: Domain Exploration
```
User: "What domains are available in the layering server?"
→ list_available_domains()

User: "Show me all architectural terms"
→ list_domain_vocabulary(domain="architect")

User: "What does 'site_context' do?"
→ translate_domain_term(domain="architect", term="site_context")
```

### Flow 2: Parameter Discovery
```
User: "What opacity ranges are available?"
→ list_opacity_ranges()

User: "Explain the 35% opacity range"
→ get_intentionality_explanation(opacity=0.35)
```

### Flow 3: Pattern Exploration
```
User: "What compositional patterns exist?"
→ list_compositional_patterns()

User: "Show me the printmaking pattern"
→ get_compositional_pattern("printmaking_overprint")

User: "Why does it use multiply blend?"
→ get_intentionality_explanation(blend_mode="multiply")
```

---

## Comparison with Other Lushy Servers

Your pattern is now consistent across servers:

### Baseball Card Enhancer
- ✅ `list_teams()`
- ✅ `list_photography_styles()`
- ✅ `get_team_colors(team_id)`

### Cocktail Aesthetics
- ✅ `list_cocktails()`
- ✅ `get_cocktail_profile(cocktail_name)`

### Layering (NOW COMPLETE)
- ✅ `list_available_domains()`
- ✅ `list_domain_vocabulary(domain)`
- ✅ `list_compositional_patterns()`
- ✅ `list_opacity_ranges()`
- ✅ `list_blend_modes()`
- ✅ `list_stack_positions()`
- ✅ `list_mask_treatments()`

---

## Updated Example Prompts

### Discovery First
```
List all available domains and show me sample terms for each
```

```
I want to explore architectural layering - show me all the terms I can use
```

```
What compositional patterns are available? I want to see what I can start with
```

### Taxonomy Understanding
```
Show me all opacity ranges and explain what each one means perceptually
```

```
List all blend modes with their spatial effects and use cases
```

```
What stack positions are available and how do they affect reading order?
```

### Comprehensive Exploration
```
Give me a complete overview of the layering system:
1. Available domains
2. Sample terms from each
3. Available compositional patterns
4. Opacity ranges
5. Blend modes
```

---

## File Locations

**Updated server**: `/home/claude/layering_visual_vocabulary_server.py`

**To deploy**:
```bash
cd ~/Documents/layering-visual-vocabulary/core_olog_files
cp ~/path/to/layering_visual_vocabulary_server.py .
cp layering_visual_vocabulary_server.py server.py
fastmcp deploy
```

**To test locally**:
```bash
cd ~/Documents/layering-visual-vocabulary/testing
cp ~/path/to/layering_visual_vocabulary_server.py .
pytest test_layering_categorical.py -v
```

---

## What This Fixes

**Problem**: "I don't know what terms are available for architects"  
**Solution**: `list_domain_vocabulary(domain="architect")`

**Problem**: "What compositional patterns exist?"  
**Solution**: `list_compositional_patterns()`

**Problem**: "What opacity ranges can I use?"  
**Solution**: `list_opacity_ranges()`

**Problem**: "I'm making blind lookups without knowing the taxonomy"  
**Solution**: 7 enumeration tools that expose the complete categorical structure

---

## Summary

You now have **complete discoverability** following the pattern from your other servers:

✅ **Enumeration tools** (list_available_domains, list_domain_vocabulary, etc.)  
✅ **Granular lookups** (translate_domain_term, get_compositional_pattern)  
✅ **Intentionality access** (get_intentionality_explanation)  
✅ **Validation** (validate_layer_stack)  
✅ **Workflow generation** (generate_comfyui_workflow)  

The UX gap is closed! 🎉
