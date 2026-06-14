from random import choice, randint

class ConceptualBlendingEngine:
    def __init__(self):
        self.abstract_concepts = [
            "ephemeral", "transient", "fleeting", "illusory", "dreamlike",
            "melancholic", "vibrant", "chaotic", "serene", "nostalgic",
            "futuristic", "ancient", "organic", "geometric", "abstract"
        ]
        self.physical_phenomena = [
            "light refraction", "shadow play", "mist formation", "crystal growth",
            "sound wave interference", "fluid dynamics", "stellar nebulae",
            "geothermal vents", "aurora borealis", "volcanic eruption",
            "ice crystallization", "sand erosion", "lightning strike",
            "rainbow formation", "bioluminescence"
        ]
        self.artistic_styles = [
            "surrealism", "abstract expressionism", "minimalism", "impressionism",
            "cubism", "dadaism", "vaporwave", "glitch art", "art nouveau",
            "baroque", "renaissance", "pointillism", "photorealism"
        ]
        self.mediums = [
            "digital painting", "oil on canvas", "watercolor", "charcoal sketch",
            "sculpture", "installation art", "mixed media", "pixel art",
            "3D rendering", "hologram", "light projection", "ink wash"
        ]

    def blend_concepts(self):
        concept1 = choice(self.abstract_concepts)
        concept2 = choice(self.abstract_concepts)
        while concept2 == concept1:
            concept2 = choice(self.abstract_concepts)
        return f"{concept1} and {concept2}"

    def combine_elements(self):
        concept_blend = self.blend_concepts()
        phenomenon = choice(self.physical_phenomena)
        style = choice(self.artistic_styles)
        medium = choice(self.mediums)
        intensity = randint(1, 10)
        complexity = randint(1, 10)

        prompt = f"An artwork depicting the essence of {concept_blend}, inspired by {phenomenon}. "
        prompt += f"Rendered in the style of {style}, using {medium}. "
        prompt += f"The overall mood should convey an intensity of {intensity}/10 and a complexity of {complexity}/10."
        return prompt
