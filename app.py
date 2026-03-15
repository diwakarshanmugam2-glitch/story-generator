from flask import Flask, render_template, request, jsonify
import time
import random

app = Flask(__name__)

# Sophisticated AI simulation logic
def generate_story_and_prompt(user_input):
    user_input_lower = user_input.lower()
    
    # Extract potential subjects (simplified NLU)
    words = user_input.split()
    subject = words[-1] if words else "world"
    if len(words) > 1:
        subject = f"{words[-2]} {words[-1]}"

    # Story Templates based on Archetypes
    if any(k in user_input_lower for k in ["space", "planet", "galaxy", "star", "alien"]):
        archetype = "cosmic"
        stories = [
            f"The silence of the {subject} was broken only by the rhythmic beep of the long-range scanners. Explorer Kael looked out at the swirling nebulae, a sea of violent purples and soft oranges. Every light year traveled was a page turned in the history of the universe. This specific region of {subject} held secrets older than time itself, hidden within the frozen cores of drifting asteroids. As the ship's engines hummed, Kael realized that their journey had only just begun. The map of the heavens was vast, and somewhere in the darkness of {subject}, a beacon was calling. It was a signal of hope, a whisper from a civilization that had been waiting for eons to be found by someone brave enough to look up.",
            f"On the desolate surface of {subject}, a lone robotic rover continued its eternal patrol. Its sensors picked up a faint, rhythmic vibration deep beneath the tectonic plates. This wasn't a natural occurrence; it was a rhythmic pulse, like a mechanical heart beat. The sky above {subject} was a deep indigo, filled with stars that didn't twinkle in the thin atmosphere. As the rover transmitted its data back across the light-years, it paused to 'look' at the horizon. A new era was dawning for this lonely rock, as the first signs of artificial life began to stir in the shadows of the ancient craters, reaching out to the stars that had seen the birth of the galaxy."
        ]
        image_prompts = [
            f"A breathtaking space nebula scene featuring {subject}, vibrant cosmic dust in shades of violet and gold, high-tech spaceship silhouette in distance, hyper-realistic, volumetric lighting, 8k resolution, cinematic space opera style.",
            f"Panoramic view of the surface of {subject} under a starry sky, futuristic structures glowing with blue energy, dusty landscape with long shadows, ultra-detailed, sci-fi concept art, dramatic lighting, epic scale."
        ]
    elif any(k in user_input_lower for k in ["forest", "magic", "dragon", "knight", "castle", "fairy"]):
        archetype = "fantasy"
        stories = [
            f"The legend of the {subject} had been whispered in taverns for generations, but few believed it existed until now. Princess Aria stood at the threshold of the hidden valley, where the air tasted like honey and the water flowed in reverse. The trees here weren't made of wood, but of shimmering silver and translucent emerald. In the center of the clearing, the fabled {subject} stood radiant, pulsating with an ancient, rhythmic magic that resonated in Aria's very bones. She knew her quest to save the kingdom ended here, or perhaps, it was a whole new beginning. The weight of her crown felt lighter as she stepped into the light, ready to embrace the destiny that the elders had foretold during the winter solstice.",
            f"Deep within the catacombs beneath {subject}, a sorcerer's apprentice found the lost tome of infinite echoes. As the first page was turned, the dust of ages formed into spectral shapes that danced around the flickering torchlight. The room smelled of old parchment and ozone, a dangerous mix of the physical and the mystical. Outside, the winds of {subject} howled, but in here, time seemed to stand still. Every word read from the book altered the reality of the chamber, shifting the stones and unveiling hidden paths. The apprentice realized that the power within {subject} was not a tool to be used, but a force to be respected, a living breath of the world's original song."
        ]
        image_prompts = [
            f"An enchanted hidden valley with {subject} as the centerpiece, magical glowing plants, iridescent mist, floating runes, fantasy digital painting, high detail, ethereal lighting, vibrant teal and magenta palette.",
            f"Epic landscape featuring a majestic {subject} under an aurora sky, ancient ruins overgrown with magical vines, cinematic fantasy art, intricate textures, masterpiece, high contrast, golden hour lighting."
        ]
    elif any(k in user_input_lower for k in ["ocean", "sea", "water", "shark", "underwater", "ship"]):
        archetype = "oceanic"
        stories = [
            f"The fathomless depths around {subject} held a silence that was almost deafening. Captain Nemo adjusted the lens of the observation deck, watching as schools of bioluminescent fish darted through the coral spires. This underwater kingdom was a world of perpetual twilight, where the crushing pressure and the cold were the only constants. Yet, in the heart of {subject}, life flourished in ways the surface world could never imagine. Huge, translucent leviathans drifted like ghosts through the current, their songs echoing up from the ocean floor. It was a realm of mystery and terrifying beauty, a final frontier that remained largely untouched by the hands of man, guarded by the weight of the sea itself.",
            f"The storm had battered the coast of {subject} for three days, but the lighthouse remained a steady beacon in the dark. Elias looked out at the churning gray waves, wondering what secrets the tides would bring in this time. Legend said that {subject} was a gateway to a lost city, visible only during the highest of tides and the darkest of moons. As the thunder rolled, a shape began to emerge from the foam—a metallic glint that didn't belong in nature. The ocean was finally giving up its ghosts, and the story of {subject} was about to change forever. The sea was no longer just a body of water; it was a hungry witness to the history of the world."
        ]
        image_prompts = [
            f"Bioluminescent underwater city in the depths of {subject}, glowing coral reefs, giant sea creatures swimming overhead, ultra-realistic water effects, cinematic lighting, 8k, subnautica style.",
            f"A dramatic sea storm crashing against the cliffs of {subject}, a lone lighthouse with a powerful beam, dark moody atmosphere, hyper-realistic waves, high detail, masterpiece, 8k."
        ]
    else:
        # Default / Mystery Archetype
        stories = [
            f"The mystery of {subject} was the talk of the town, a puzzle that no one could solve. In the quiet hours of the night, a detective began to connect the dots on their corkboard, seeing patterns in the chaos. Each clue led further into the shadows of {subject}, revealing a web of secrets that stretched back decades. The city hummed outside the window, oblivious to the truth that was slowly coming to light. By the time the sun rose over the skyline of {subject}, the first piece of the puzzle had clicked into place. This wasn't just a simple case anymore; it was a revelation that would change the very fabric of the city and its people forever.",
            f"The old clock in the center of {subject} struck thirteen, a sound that shouldn't have been possible. Around the plaza, people stopped in their tracks, looking up at the ancient brass face and the whirring gears. Something fundamental had shifted in the timeline of {subject}. Shadows began to move independently of their owners, and the air crackled with a static energy that smelled of burnt ozone. A young girl reached out and touched a floating droplet of water that hung suspended in mid-air. Time had fractured, and the town of {subject} was now at the center of a temporal storm. The journey through this new reality was only beginning, and nothing would ever be the same."
        ]
        image_prompts = [
            f"A mysterious and atmospheric scene of {subject} at midnight, long cinematic shadows, dramatic street lighting, film noir style, high contrast, hyper-detailed, 8k.",
            f"Surreal landscape where time has stopped in {subject}, floating objects, distorted lighting, dream-like atmosphere, digital art, masterpiece, high detail, vibrant but moody colors."
        ]

    # Select random variant for even more variety
    idx = random.randint(0, 1)
    story = stories[idx]
    image_prompt = image_prompts[idx]

    # Dynamically inject more of user input if possible
    if len(words) > 3:
        story = story.replace("The mystery", f"The unusual mystery of {user_input}")
    
    # Ensure story is within 120-150 words (dynamic padding/trimming)
    words_list = story.split()
    if len(words_list) < 120:
        fillers = [
            " It was a moment that redefined the very essence of existence, a testament to the unyielding power of the human spirit in the face of the unknown.",
            " Every detail of the scene was etched into memory, a vibrant snapshot of a world that existed balanced on the edge of a dream.",
            " No one could have predicted the ripples this would cause, spreading through the history of the land like ink in clear water."
        ]
        story += random.choice(fillers)
    
    # Re-verify word count
    words_list = story.split()
    if len(words_list) > 150:
        story = " ".join(words_list[:149]) + "."

    return story, image_prompt

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate():
    data = request.json
    user_prompt = data.get('prompt', '')
    
    if not user_prompt:
        return jsonify({'error': 'Prompt is required'}), 400
    
    # Simulate processing time
    time.sleep(1.5)
    
    story, image_prompt = generate_story_and_prompt(user_prompt)
    
    return jsonify({
        'story': story,
        'image_prompt': image_prompt
    })

if __name__ == '__main__':
    # Use host='0.0.0.0' to ensure it's accessible locally and specify port
    app.run(host='0.0.0.0', port=5000, debug=True)
