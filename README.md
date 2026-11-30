<div align="center">

# 📼 THE LAST RENTAL STORE

*Original title: A Última Locadora*

### Some games should never be played.

![Python](https://img.shields.io/badge/Python-3.14.2-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pygame CE](https://img.shields.io/badge/Pygame_CE-2.5.8-374F3C?style=for-the-badge)
![Retro](https://img.shields.io/badge/Retro-16--bit-9945FF?style=for-the-badge)
![Genre](https://img.shields.io/badge/Psychological_Horror-FF47A6?style=for-the-badge)
![Version](https://img.shields.io/badge/Version-1.0.0-45E5E9?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Completed-39865C?style=for-the-badge)

**Scarlet Jam 3 × GTI | 2026**

*Theme: 16-bit Retro*

</div>

---

## 📑 Table of Contents

- [About the Game](#section-about-the-game)
- [Concept](#section-concept)
- [Creative Influences](#section-creative-influences)
- [The Three Cartridges](#section-the-three-cartridges)
- [Game Mechanics](#section-game-mechanics)
- [Controls](#section-controls)
- [Technical Development](#section-technical-development)
- [Art Direction](#section-art-direction)
- [Sound Design](#section-sound-design)
- [Project Structure](#section-project-structure)
- [Installation and Running the Game](#section-installation-and-running-the-game)
- [Technologies and Tools](#section-technologies-and-tools)
- [Content Warning](#section-content-warning)
- [Credits](#section-credits)
- [Game Jam](#section-game-jam)
- [Final Thoughts](#section-final-thoughts)

---

<a name="section-about-the-game"></a>

## 📺 About the Game

It was supposed to be just another closing shift.

Lia, a young employee at a video game rental store, is about to finish her first night shift alone when she discovers three mysterious cartridges hidden in the storage room.

Untitled, unmarked, and seemingly untouched by time, the cartridges appear to be connected to an old story told by the store's employees.

An urban legend. A joke.

Or at least, that's what Lia believed.

Driven by curiosity, she decides to try the first cartridge.

When she returns, she realizes that something has changed.

The television is no longer off.

The door won't open.

Her surroundings begin to lose their familiarity.

And the games seem to know more about her than they should.

To escape, Lia must navigate three distinct realities, decipher puzzles, and question her own perception.

**Not every game ends when you turn off the console.**

---

<a name="section-concept"></a>

## 🎮 Concept

The Last Rental Store is a narrative-driven psychological horror and puzzle game developed in Python using Pygame Community Edition for Scarlet Jam 3 × GTI.

The project explores the contrast between the nostalgia of retro video games and the unease that arises when familiar spaces transform into strange and threatening environments.

The experience prioritizes:

- Narrative immersion;
- Atmospheric horror;
- Environmental exploration;
- Clue interpretation;
- Interconnected puzzles;
- Progressive transformations of reality;
- Environmental storytelling;
- Distinct visual and audio identities.

Fear does not necessarily stem from the presence of a monster, but from the gradual loss of certainty about what is real.

---

<a name="section-creative-influences"></a>

## 📚 Creative Influences

The identity of The Last Rental Store was shaped by a combination of literary, cultural, cinematic, and aesthetic influences.

### 🚪 Backrooms and Liminal Spaces

The Backrooms aesthetic inspired the progressive transformation of the rental store.

A once familiar, welcoming, and predictable space begins to undergo inexplicable structural changes.

Doors appear where walls once stood.

The lighting loses its color.

The architecture no longer follows logic.

The feeling of being alone gives way to the feeling of being watched.

The goal was to explore the unease evoked by environments that look familiar but no longer behave as they should.

### 🕹️ 1980s Arcades

The neon colors, cartridges, consoles, CRT monitors, and nostalgic atmosphere of the rental store were inspired by the arcade and video game culture of the 1980s.

This aesthetic serves as the narrative's starting point: a vibrant, seemingly safe and familiar environment.

As Lia progresses, this visual identity is gradually deconstructed.

Nostalgia, initially associated with comfort, becomes part of the horror itself.

### 🎞️ Early Cinema, VHS, and Surveillance

Each cartridge has its own audiovisual language.

The first evokes the early decades of cinema, featuring sepia tones, film grain, scratches, and intertitles.

The second explores the aesthetics of VHS recordings, with interference, distortion, and faded colors.

The third adopts the visual language of surveillance systems, industrial monitors, and institutional environments.

These choices help create three distinct experiences within a single narrative.

---

<a name="section-the-three-cartridges"></a>

## 🕰️ The Three Cartridges

Each cartridge has its own visual identity, soundscape, literary inspiration, and puzzle-solving logic.

### I — The Hungry Clock

> Time waits for no one. But perhaps it is hungry.

**Literary inspiration:**
Alice's Adventures in Wonderland, by Lewis Carroll.

**Visual identity:**
Early cinema, sepia tones, and surrealist fantasy.

A seemingly harmless tea room houses a clock that does not appear to obey the conventional rules of time.

Everyday objects take on unusual meanings, and the logic of the environment echoes the absurd and symbolic language found in Carroll's work.

This inspiration is also reflected in the deconstruction of the relationships between time, language, and reality.

The puzzle explores metaphorical interpretation, strangeness, and the disruption of expectations.

---

### II — The Call

> All requests must comply with the procedure.

**Literary inspiration:**
Franz Kafka, particularly The Trial.

**Visual identity:**
VHS, institutional bureaucracy, and analog technology.

A seemingly abandoned telephone exchange continues to operate according to rules Lia does not understand.

There are no employees to guide her.

The procedures seem arbitrary.

The telephones keep ringing.

Inspired by Kafkaesque bureaucratic absurdity, the setting explores the individual's helplessness in the face of an impersonal, incomprehensible, and seemingly unavoidable system.

The horror arises from the need to obey rules whose origins and purpose remain unknown.

---

### III — The Observer

> You are being watched.

**Literary inspiration:**
1984, by George Orwell.

**Visual identity:**
Surveillance, institutional propaganda, and CRT monitors.

In a room dominated by cameras and monitors, Lia is no longer merely an observer.

Her image, her movements, and her very identity become part of a system that seems to track her every action.

Inspired by the concepts of surveillance, control, and loss of privacy present in Orwell's work, the final cartridge explores the relationship between observing and being observed.

The player begins to question not only what they are seeing, but also who controls their perception.

---

<a name="section-game-mechanics"></a>

## 🧩 Game Mechanics

| Mechanic | Description |
|---|---|
| Exploration | Free movement throughout the environments. |
| Investigation | Interaction with objects and environmental elements. |
| Puzzles | Solving puzzles by interpreting clues. |
| Narrative progression | Events triggered by player actions. |
| Interconnected clues | Information discovered in one cartridge may be relevant in another. |
| Attempt system | Each puzzle allows up to two mistakes before leading to the alternative ending. |
| Environmental deterioration | Visual and narrative changes based on progression and mistakes. |
| Alternative endings | Two outcomes determined by player performance. |

Mandatory investigation steps were implemented to ensure that essential information is presented before the player attempts to solve the puzzles.

Premature interactions do not consume attempts.

The goal is to preserve the interpretive difficulty of the puzzles without penalizing players for being unfamiliar with the interaction rules.

---

<a name="section-controls"></a>

## 🕹️ Controls

| Key | Action |
|---|---|
| W, A, S, D | Move Lia |
| Arrow keys | Move Lia |
| E | Interact, investigate, and advance dialogue |
| ENTER | Confirm answers |
| ESC | Return to the menu on supported screens |

The main menu also supports mouse navigation.

---

<a name="section-technical-development"></a>

## 💻 Technical Development

Beyond its narrative experience, The Last Rental Store represents a practical exploration of programming, computer graphics, software architecture, and digital audio processing concepts.

The game was developed using Python and the Pygame Community Edition library.

### Development Environment

| Technology | Version |
|---|---|
| Python | 3.14.2 |
| Pygame Community Edition | 2.5.8 |
| SDL | 2.32.10 |
| Development operating system | Windows |

Pygame Community Edition is installed through the `pygame-ce` package, but retains the `pygame` name in Python imports.

```python
import pygame
```

### Modular Architecture

The project was structured around separation of concerns, with components organized according to their responsibilities.

This approach facilitates maintenance, debugging, and the independent development of different systems.

The components were organized into modules responsible for game logic, rendering, user interface, audio, and environment construction.

```mermaid
flowchart TD

    MAIN["main.py"]

    MAIN --> SETTINGS["settings.py"]
    MAIN --> GAME["game/"]
    MAIN --> GRAPHICS["graphics/"]
    MAIN --> SCENES["scenes/"]
    MAIN --> UI["ui/"]

    GAME --> PLAYER["Character and collisions"]
    GAME --> PUZZLES["Puzzle validation"]
    GAME --> STATE["Game states"]
    GAME --> AUDIO["Audio and sound effects"]
    GAME --> INTERACTION["Interactions"]

    GRAPHICS --> EFFECTS["Visual effects"]
    GRAPHICS --> TRANSITIONS["Transitions"]

    SCENES --> STORE["Rental store"]
    SCENES --> CARTRIDGES["Cartridges"]
    SCENES --> ENDINGS["Endings"]

    UI --> MENU["Menu"]
    UI --> DIALOGUE["Dialogue"]
    UI --> THEME["Visual themes"]

    AUDIO --> ASSETS["assets/"]
    PLAYER --> ASSETS
```

### State Machine

Game progression is organized through a state machine responsible for controlling transitions between the rental store, the cartridges, and the endings.

```mermaid
flowchart TD

    MENU["Main menu"] --> STORE["Rental store"]

    STORE --> C1["The Hungry Clock"]

    C1 -->|Success| A1["Rental store - Anomaly"]

    A1 --> C2["The Call"]

    C2 -->|Success| A2["Rental store - Collapse"]

    A2 --> C3["The Observer"]

    C3 -->|Success| A3["Restored rental store"]

    A3 --> GOOD["Good ending"]

    C1 -->|Attempts exhausted| BAD["Bad ending"]
    C2 -->|Attempts exhausted| BAD
    C3 -->|Attempts exhausted| BAD

    GOOD --> MENU
    BAD --> MENU
```

The narrative flow uses state variables to manage investigation stages, discovered clues, and the conditions required to unlock new interactions.

### Computer Graphics

Many of the environments and environmental elements were constructed programmatically using Pygame's drawing primitives.

Rather than relying exclusively on pre-made background images, the project uses code to construct and modify environments at runtime.

The techniques explored include:

- Geometric shape rendering;
- Pixel art environment construction;
- Individual pixel manipulation;
- Pixel matrices;
- Gradients;
- Transparency and surface compositing;
- Lighting with spatial attenuation;
- Grayscale conversion;
- Color filtering;
- Film grain;
- Scanlines;
- Analog interference;
- Horizontal distortion;
- Time-dependent animations;
- Visual tracking of the player's position;
- Graphics surface caching.

### Resolution and Rendering

The game uses a logical resolution of 320 × 240 pixels, scaled up to the display window while preserving the retro aesthetic of its graphical elements.

The reference scale is three times the logical resolution.

| Setting | Value |
|---|---|
| Logical resolution | 320 × 240 |
| Reference resolution | 960 × 720 |
| Aspect ratio | 4:3 |
| Target FPS | 60 |

Interface text is rendered directly at the scaled-up resolution to improve readability.

### Character Animation

Lia's animation system includes:

- Four-directional movement;
- Walking animations;
- Idle breathing animation;
- Facing direction control;
- Collision detection;
- Footstep synchronization with movement.

The animations combine graphical assets with programmatic logic, allowing the character to respond to movement and game states.

### Puzzle System

The puzzles have dedicated structures for managing answers, attempts, and completion conditions.

The project includes two main types of validation:

- Single-answer puzzles;
- Sequence-based puzzles.

This separation allows validation logic to be reused across different narrative contexts.

Mandatory investigation requirements are independent of the attempt system.

### Digital Audio Processing

One of the project's distinctive technical features is the programmatic synthesis of sound effects.

The effects were created in Python through audio sample manipulation, mathematical functions, and signal generation.

The concepts explored include:

- Digital signal representation;
- Frequency and amplitude;
- Periodic waveforms;
- Noise;
- Modulation;
- Amplitude envelopes;
- Signal combination;
- PCM samples;
- Audio channel playback.

The system programmatically generates 19 sound effects during game initialization.

These effects include interactions, footsteps, telephones, clocks, interference, transitions, and ambient sounds.

Synthesis makes it possible to provide audio feedback without relying exclusively on external audio files.

### Audio Management

Music playback and sound effects are handled by separate modules.

The system includes:

- Context-dependent music playback;
- Volume control;
- Transitions between soundscapes;
- Looping playback;
- Simultaneous sound effects;
- Channel management;
- Footstep synchronization with movement;
- Puzzle-related audio events.

---

<a name="section-art-direction"></a>

## 🎨 Art Direction

The game's visual identity is organized around four main visual styles.

| Environment | Visual identity |
|---|---|
| Rental store | Neon, nostalgia, and arcade culture |
| The Hungry Clock | Vintage film and surrealism |
| The Call | VHS and institutional decay |
| The Observer | Surveillance and industrial dystopia |

Each environment has its own color palette, designed to support its narrative concept.

### Official Rental Store Palette

| Color | HEX |
|---|---|
| Midnight | `#100D1C` |
| Deep Violet | `#25163E` |
| Neon Purple | `#9945FF` |
| Neon Magenta | `#FF47A6` |
| Neon Cyan | `#45E5E9` |
| Soft White | `#F1E9FF` |

### Palette — The Hungry Clock

| Color | HEX |
|---|---|
| Dark Sepia | `#211C15` |
| Aged Wood | `#493C2C` |
| Bronze | `#806B4E` |
| Medium Sepia | `#B09A74` |
| Parchment | `#D6C5A0` |
| Ivory | `#EFE3C9` |

### Palette — The Call

| Color | HEX |
|---|---|
| Dark Gray | `#282F30` |
| Institutional Green | `#53645F` |
| Analog Green | `#77938D` |
| Faded Pink | `#AE979E` |
| Aged Beige | `#BEA97B` |
| Light Gray | `#D1CBBB` |

### Palette — The Observer

| Color | HEX |
|---|---|
| Industrial Black | `#111614` |
| Concrete Green | `#303A35` |
| Military Green | `#505A4D` |
| Institutional Gray | `#81887B` |
| Faded White | `#ADB3A6` |
| Warning Red | `#8C3838` |

### Deterioration of Reality

The deterioration of the rental store serves as a storytelling device: the environment itself communicates the progression of the story without relying exclusively on dialogue.

The transformations include color changes, television interference, and alterations to the architecture of the environment.

The familiar space becomes increasingly unrecognizable, reinforcing the influence of the Backrooms and liminal horror.

---

<a name="section-sound-design"></a>

## 🎧 Sound Design

The soundtrack accompanies the emotional and visual transformation of each environment.

The project features seven music tracks produced with the assistance of Google Flow Music.

| Track | Environment |
|---|---|
| Aisle 4 at 11 PM | Menu and rental store |
| Corrupted Rental 1996 | Deteriorated rental store |
| Gramophone at Midnight | The Hungry Clock |
| Twisted Dark Synth Pads | The Call |
| Unsettling Dystopian Surveillance Ambient | The Observer |
| Corridor of Faded VHS | Bad ending |
| Lo-Fi Safe Room Sunrise | Good ending |

In addition to the soundtrack, the game features 19 sound effects synthesized in Python, used to reinforce the atmosphere and provide feedback on player actions.

The sound design was developed to complement the different visual styles and accompany the progressive deterioration of reality.

---

<a name="section-project-structure"></a>

## 📁 Project Structure

```text
a-ultima-locadora/
│
├── assets/
│   ├── audio/
│   │   └── music/
│   └── sprites/
│       └── lia.png
│
├── game/
│   ├── audio.py
│   ├── interactions.py
│   ├── player.py
│   ├── puzzle.py
│   ├── sfx.py
│   └── state.py
│
├── graphics/
│   ├── film.py
│   ├── surveillance.py
│   ├── transitions.py
│   └── vhs.py
│
├── scenes/
│   ├── cartridge_one.py
│   ├── cartridge_two.py
│   ├── cartridge_three.py
│   ├── endings.py
│   └── store.py
│
├── ui/
│   ├── dialogue.py
│   ├── menu.py
│   └── theme.py
│
├── main.py
├── settings.py
├── requirements.txt
├── .gitignore
└── README.md
```

### Module Responsibilities

| Module | Responsibility |
|---|---|
| `assets/` | Graphical assets and audio files. |
| `game/` | Game rules, states, character, puzzles, interactions, and audio. |
| `graphics/` | Visual effects and cinematic transitions. |
| `scenes/` | Construction and behavior of game environments. |
| `ui/` | Menus, dialogue, and the visual identity of the interface. |
| `main.py` | System orchestration and main game loop. |
| `settings.py` | Global project settings. |
| `requirements.txt` | External project dependencies. |
| `.gitignore` | Version control exclusion rules. |

---

<a name="section-installation-and-running-the-game"></a>

## ⚙️ Installation and Running the Game

### Prerequisites

- Python 3.14.2 — the version used during development;
- Git;
- Pygame Community Edition 2.5.8.

The project was developed and validated in a Windows environment.

### 1. Clone the Repository

```bash
git clone https://github.com/xtheredviper/a-ultima-locadora.git
```

If the repository is private, you will need permission to access it.

### 2. Navigate to the Project Directory

```bash
cd a-ultima-locadora
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Virtual Environment

**Windows — PowerShell:**

```powershell
.\.venv\Scripts\Activate.ps1
```

**Linux / macOS:**

```bash
source .venv/bin/activate
```

### 5. Upgrade pip

```bash
python -m pip install --upgrade pip
```

### 6. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

The `requirements.txt` file contains:

```text
pygame-ce==2.5.8
```

> The project uses Pygame Community Edition.
> There is no need to install the standard pygame package alongside pygame-ce.

### 7. Run the Game

```bash
python main.py
```

### Running Without Activating the Virtual Environment

If PowerShell prevents the virtual environment activation script from running, use the virtual environment's Python interpreter directly:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

```powershell
.\.venv\Scripts\python.exe main.py
```

---

<a name="section-technologies-and-tools"></a>

## 🛠️ Technologies and Tools

<div align="center">

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pygame CE](https://img.shields.io/badge/Pygame_CE-374F3C?style=for-the-badge)
![VS Code](https://img.shields.io/badge/VS_Code-007ACC?style=for-the-badge&logo=visualstudiocode&logoColor=white)
![Git](https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white)
![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)
![OpenAI](https://img.shields.io/badge/OpenAI-412991?style=for-the-badge&logo=openai&logoColor=white)
![Google Flow](https://img.shields.io/badge/Google_Flow_Music-4285F4?style=for-the-badge&logo=google&logoColor=white)

</div>

| Tool | Purpose |
|---|---|
| Python | Primary development language |
| Pygame Community Edition | Rendering, event handling, audio, and game management |
| Visual Studio Code | Development environment |
| Git | Version control |
| GitHub | Hosting and collaboration |
| ChatGPT — OpenAI | Creative and technical assistance |
| Google Flow Music | Soundtrack production |

---

<a name="section-content-warning"></a>

## ⚠️ Content Warning

The game contains elements of psychological horror, references to disturbing situations and implied violence, claustrophobic environments, visual interference, changes in brightness, and tension-inducing sound effects.

The experience explores themes related to loss of control, perception of reality, and surveillance.

People sensitive to visual or auditory stimuli should consider these characteristics before playing.

---

<a name="section-credits"></a>

## 👥 Credits

### Project Team

- Carolini Brito
- Jaqueline Andrade Rosa

### Artificial Intelligence Assistance

**ChatGPT — OpenAI**

Used as an assistance tool for programming, software architecture, computer graphics, sound synthesis, ideation, and project refinement.

Artificial intelligence was integrated into the development process as a creative and technical support tool, with human direction, selection, review, and validation.

### Music Production

Soundtrack produced with the assistance of Google Flow Music.

### Literary and Cultural Influences

- Alice's Adventures in Wonderland — Lewis Carroll;
- The Trial — Franz Kafka;
- 1984 — George Orwell;
- Backrooms and liminal spaces;
- 1980s arcade culture;
- Early cinema and VHS aesthetics.

These references served as thematic, narrative, and aesthetic inspiration for the creation of an original experience.

---

<a name="section-game-jam"></a>

## 🏆 Game Jam

Project developed for:

**Scarlet Jam 3 × GTI — 2026**

| Information | Description |
|---|---|
| Theme | 16-bit Retro |
| Genre | Psychological horror |
| Subgenre | Puzzle / Narrative |
| Development platform | PC |
| Language | Python |
| Library | Pygame Community Edition |
| Version | 1.0.0 |

---

<a name="section-final-thoughts"></a>

## 📖 Final Thoughts

The Last Rental Store was born from a desire to explore how different artistic languages, literary references, and computing concepts can coexist within an interactive experience.

Rather than simply recreating the aesthetic of retro video games, the project seeks to use nostalgia as a storytelling tool.

Literature inspires the design of the puzzles.

Computer graphics bring the deterioration of the environments to life.

Audio processing heightens the tension.

Software architecture connects these elements into an interactive experience.

What initially evokes a sense of safety gradually becomes the source of unease.

The rental store remains the same.

Or perhaps it never was.

---

<div align="center">

### 📼 RETURN PENDING

*Some games should never be played.*

**THE LAST RENTAL STORE © 2026**

![End](https://img.shields.io/badge/REC-23%3A47-FF47A6?style=for-the-badge)

</div>
