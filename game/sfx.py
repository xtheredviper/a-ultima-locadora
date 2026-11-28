
import math
import random

from array import array

import pygame


# ========================================
# SOUND CONFIGURATION
# ========================================

SFX_VOLUME = 0.42

STEP_INTERVAL = 175

TAU = math.tau


# ========================================
# WAVE GENERATORS
# ========================================

def sine(frequency, time):

    return math.sin(
        TAU * frequency * time
    )


def decay(time, strength):

    return math.exp(
        -time * strength
    )


def pulse(time, period, length):

    return 1.0 if time % period < length else 0.0


# ========================================
# PROCEDURAL SOUND GENERATORS
# ========================================

# SOFT FOOTSTEP

def footstep_wave(t, noise):

    impact = sine(85, t) * 0.45
    texture = noise * 0.55

    return (
        impact + texture
    ) * decay(t, 35)


# DIALOGUE CLICK

def dialogue_wave(t, noise):

    return (
        sine(650, t) * 0.5
        + sine(950, t) * 0.2
    ) * decay(t, 65)


# ITEM SELECTION

def select_wave(t, noise):

    frequency = 480 + t * 1800

    return sine(
        frequency, t
    ) * decay(t, 20)


# CLOCK TICK

def tick_wave(t, noise):

    return (
        noise * 0.55
        + sine(1050, t) * 0.45
    ) * decay(t, 55)


# CLOCK TOCK

def tock_wave(t, noise):

    return (
        noise * 0.40
        + sine(620, t) * 0.60
    ) * decay(t, 42)


# CLOCK MECHANISM

def clock_mechanism_wave(t, noise):

    local_time = t % 0.13

    return (
        sine(240, t) * 0.35
        + noise * 0.45
    ) * decay(local_time, 35)


# ANTIQUE TELEPHONE RING

def phone_wave(t, noise):

    local_time = t % 0.48

    if local_time >= 0.30:
        return 0.0

    bell = (
        sine(1050, t) * 0.35
        + sine(1420, t) * 0.25
        + sine(1680, t) * 0.12
    )

    vibration = (
        0.75
        + sine(18, t) * 0.25
    )

    return (
        bell
        * vibration
        * decay(local_time, 4)
    )


# ELECTRONIC SIGNAL

def electronic_wave(t, noise):

    frequency = (
        720 if t < 0.08 else 480
    )

    return (
        sine(frequency, t)
        * decay(t, 15)
        * 0.65
    )


# PUZZLE SUCCESS

def success_wave(t, noise):

    notes = [440, 554, 659]

    index = min(
        len(notes) - 1,
        int(t / 0.14)
    )

    local_time = t % 0.14

    frequency = notes[index]

    return (
        sine(frequency, local_time) * 0.6
        + sine(frequency * 2, local_time) * 0.1
    ) * decay(local_time, 6)


# PUZZLE ERROR

def error_wave(t, noise):

    return (
        sine(135, t) * 0.4
        + sine(142, t) * 0.25
        + noise * 0.05
    ) * decay(t, 7)


# SUPERNATURAL ANOMALY

def anomaly_wave(t, noise):

    frequency = 170 - 75 * t

    low_drone = sine(
        frequency, t
    ) * 0.45

    interference = (
        noise
        * 0.16
        * pulse(t, 0.19, 0.08)
    )

    return (
        low_drone + interference
    ) * decay(t, 2)


# FLUORESCENT LIGHT HUM

def fluorescent_wave(t, noise):

    return (
        sine(60, t) * 0.30
        + sine(120, t) * 0.10
        + sine(180, t) * 0.03
    ) * (
        0.92 + sine(2, t) * 0.08
    )


# CORRUPTED STORE HUM

def corrupted_hum_wave(t, noise):

    electrical = (
        sine(60, t) * 0.22
        + sine(61, t) * 0.15
        + sine(120, t) * 0.10
    )

    interference = (
        noise
        * 0.13
        * pulse(t, 0.5, 0.08)
    )

    return electrical + interference


# SURVEILLANCE EQUIPMENT

def surveillance_hum_wave(t, noise):

    return (
        sine(55, t) * 0.30
        + sine(110, t) * 0.12
        + sine(440, t) * 0.02
    ) * (
        0.90 + sine(1, t) * 0.10
    )


# INFINITE CORRIDOR

def corridor_wave(t, noise):

    return (
        sine(60, t) * 0.30
        + sine(63, t) * 0.15
        + sine(120, t) * 0.06
        + noise * 0.025
    )


# BIRDSONG

def bird_wave(t, noise):

    local_time = t % 0.22

    if local_time >= 0.15:
        return 0.0

    frequency = (
        1600
        + 420 * sine(5, local_time)
    )

    shape = math.sin(
        math.pi * local_time / 0.15
    )

    return (
        sine(frequency, local_time)
        * shape
        * 0.40
    )


# CINEMA PROJECTOR

def projector_wave(t, noise):

    local_time = t % 0.065

    mechanical = (
        noise * 0.40
        + sine(95, t) * 0.25
    )

    return (
        mechanical
        * decay(local_time, 65)
    )


# VHS STATIC

def vhs_wave(t, noise):

    interference = (
        0.4
        + pulse(t, 0.6, 0.14) * 0.6
    )

    return (
        noise
        * interference
        * 0.35
    )


# SURVEILLANCE TERMINAL BOOT

def boot_wave(t, noise):

    local_time = t % 0.40

    if local_time >= 0.10:
        return 0.0

    notes = [520, 780, 1040, 650]

    index = int(t / 0.40) % len(notes)

    return (
        sine(notes[index], local_time)
        * decay(local_time, 16)
        * 0.5
    )


# ========================================
# SOUND REGISTRY
# ========================================

# name: (duration, wave function, gain)

SOUND_DEFINITIONS = {
    "footstep": (
        0.11, footstep_wave, 0.42
    ),

    "dialogue": (
        0.055, dialogue_wave, 0.22
    ),

    "select": (
        0.18, select_wave, 0.50
    ),

    "tick": (
        0.085, tick_wave, 0.45
    ),

    "tock": (
        0.10, tock_wave, 0.45
    ),

    "clock_mechanism": (
        0.80, clock_mechanism_wave, 0.60
    ),

    "phone": (
        0.96, phone_wave, 0.50
    ),

    "electronic": (
        0.20, electronic_wave, 0.42
    ),

    "success": (
        0.42, success_wave, 0.60
    ),

    "error": (
        0.35, error_wave, 0.55
    ),

    "anomaly": (
        0.85, anomaly_wave, 0.65
    ),

    "fluorescent": (
        2.0, fluorescent_wave, 0.20
    ),

    "corrupted_hum": (
        2.0, corrupted_hum_wave, 0.32
    ),

    "surveillance_hum": (
        2.0, surveillance_hum_wave, 0.32
    ),

    "corridor_hum": (
        2.0, corridor_wave, 0.38
    ),

    "birds": (
        0.66, bird_wave, 0.30
    ),

    "projector": (
        1.30, projector_wave, 0.55
    ),

    "vhs_static": (
        1.20, vhs_wave, 0.48
    ),

    "terminal_boot": (
        1.60, boot_wave, 0.55
    )
}


# ========================================
# AMBIENT SOUNDS BY CONTEXT
# ========================================

AMBIENCE = {
    "store_normal": "fluorescent",
    "store_corrupted": "corrupted_hum",
    "observer": "surveillance_hum",
    "bad_ending": "corridor_hum",

    "transition_film": "projector",
    "transition_vhs": "vhs_static",
    "transition_surveillance": "terminal_boot"
}


# ========================================
# PROCEDURAL SOUND SYNTHESIS
# ========================================

def synthesize_sound(
    duration,
    wave,
    sample_rate,
    channels,
    seed
):

    samples = array("h")

    rng = random.Random(seed)

    total_samples = max(
        1,
        int(duration * sample_rate)
    )

    attack = 0.004

    release = min(
        0.025,
        duration / 3
    )

    for index in range(total_samples):

        t = index / sample_rate

        noise = rng.uniform(-1, 1)

        value = wave(t, noise)

        # Soft attack and release.
        # Reduce abrupt clicks.

        envelope = max(
            0.0,
            min(
                1.0,
                t / attack,
                (duration - t) / release
            )
        )

        value *= envelope

        value = max(
            -1.0,
            min(1.0, value)
        )

        # Convert to signed 16-bit PCM

        pcm = int(
            value * 32767
        )

        # Duplicate mono signal for stereo

        for _ in range(channels):

            samples.append(pcm)

    return pygame.mixer.Sound(
        buffer=samples.tobytes()
    )


# ========================================
# SOUND EFFECTS MANAGER
# ========================================

class SoundEffects:

    def __init__(self):

        self.enabled = False

        self.sounds = {}

        self.context = None

        self.volume = SFX_VOLUME

        self.last_step_at = -1000
        self.next_environment_at = 0

        self.last_position = None
        self.last_player = None

        self.clock_alternation = False

        self.initialize()

    # ====================================
    # INITIALIZATION
    # ====================================

    def initialize(self):

        mixer_config = pygame.mixer.get_init()

        if mixer_config is None:

            print(
                "[SFX] Mixer unavailable."
            )

            return

        frequency, sample_format, channels = (
            mixer_config
        )

        # The generated buffer uses signed
        # 16-bit audio in native byte order.

        if (
            sample_format != -16
            or channels not in (1, 2)
        ):

            print(
                "[SFX] Unsupported mixer format."
            )

            return

        try:

            # Reserve four independent channels

            pygame.mixer.set_num_channels(
                max(
                    8,
                    pygame.mixer.get_num_channels()
                )
            )

            pygame.mixer.set_reserved(4)

            self.ambient_channel = (
                pygame.mixer.Channel(0)
            )

            self.step_channel = (
                pygame.mixer.Channel(1)
            )

            self.event_channel = (
                pygame.mixer.Channel(2)
            )

            self.environment_channel = (
                pygame.mixer.Channel(3)
            )

            # Generate all sounds once

            for index, (
                name,
                definition
            ) in enumerate(
                SOUND_DEFINITIONS.items()
            ):

                duration, wave, gain = definition

                sound = synthesize_sound(
                    duration,
                    wave,
                    frequency,
                    channels,
                    seed=1984 + index
                )

                sound.set_volume(
                    self.volume * gain
                )

                self.sounds[name] = sound

            self.enabled = True

            print(
                f"[SFX] {len(self.sounds)} "
                "procedural sounds generated."
            )

        except (pygame.error, ValueError) as error:

            self.enabled = False

            print(
                f"[SFX] Initialization failed: {error}"
            )

    # ====================================
    # GLOBAL VOLUME
    # ====================================

    def set_volume(self, volume):

        self.volume = max(
            0.0,
            min(1.0, volume)
        )

        if not self.enabled:
            return

        for name, sound in self.sounds.items():

            gain = SOUND_DEFINITIONS[name][2]

            sound.set_volume(
                self.volume * gain
            )

    # ====================================
    # EVENT SOUNDS
    # ====================================

    def play(self, name):

        if not self.enabled:
            return

        sound = self.sounds.get(name)

        if sound is not None:

            self.event_channel.play(
                sound
            )

    # ====================================
    # CONTEXT MANAGEMENT
    # ====================================

    def set_context(self, context):

        if not self.enabled:
            return

        if self.context == context:
            return

        self.context = context

        # Stop sounds belonging to the
        # previous environment.

        self.ambient_channel.stop()
        self.environment_channel.stop()
        self.step_channel.stop()

        self.last_position = None
        self.last_player = None

        ticks = pygame.time.get_ticks()

        self.last_step_at = ticks - STEP_INTERVAL
        self.next_environment_at = ticks + 600

        self.clock_alternation = False

        # Start the new ambient loop

        ambient_name = AMBIENCE.get(context)

        if ambient_name:

            sound = self.sounds.get(
                ambient_name
            )

            if sound is not None:

                self.ambient_channel.play(
                    sound,
                    loops=-1,
                    fade_ms=250
                )

    # ====================================
    # FOOTSTEPS
    # ====================================

    def update_footsteps(
        self,
        player,
        movement_allowed
    ):

        if player is None:

            self.last_position = None
            self.last_player = None

            return

        ticks = pygame.time.get_ticks()

        position = player.rect.topleft

        # Ignore position differences when
        # switching between player instances.

        if self.last_player is not player:

            self.last_player = player
            self.last_position = position

            return

        moved = (
            self.last_position is not None
            and self.last_position != position
        )

        self.last_position = position

        if not movement_allowed:
            return

        if not moved:
            return

        if ticks - self.last_step_at < STEP_INTERVAL:
            return

        self.step_channel.play(
            self.sounds["footstep"]
        )

        # Softer footsteps in the clock room

        volume = 0.75 if self.context == "hungry_clock" else 1.0

        self.step_channel.set_volume(
            volume
        )

        self.last_step_at = ticks

    # ====================================
    # ENVIRONMENTAL EVENTS
    # ====================================

    def update_environment(self):

        ticks = pygame.time.get_ticks()

        if ticks < self.next_environment_at:
            return

        sound_name = None
        interval = 1000

        # Alternating clock mechanism

        if self.context == "hungry_clock":

            sound_name = (
                "tick"
                if not self.clock_alternation
                else "tock"
            )

            self.clock_alternation = (
                not self.clock_alternation
            )

            interval = 1000

        # Distant ringing telephones

        elif self.context == "phone_exchange":

            sound_name = "phone"

            interval = random.randint(
                3200, 5200
            )

        # Occasional electronic signals

        elif self.context == "observer":

            sound_name = "electronic"

            interval = random.randint(
                3500, 6500
            )

        # Birds outside the video store

        elif self.context == "good_ending":

            sound_name = "birds"

            interval = random.randint(
                2800, 5000
            )

        if sound_name is not None:

            self.environment_channel.play(
                self.sounds[sound_name]
            )

        self.next_environment_at = (
            ticks + interval
        )

    # ====================================
    # MAIN UPDATE
    # ====================================

    def update(
        self,
        context,
        player=None,
        movement_allowed=False
    ):

        if not self.enabled:
            return

        self.set_context(context)

        self.update_footsteps(
            player,
            movement_allowed
        )

        self.update_environment()

    # ====================================
    # CLEANUP
    # ====================================

    def shutdown(self):

        if not self.enabled:
            return

        self.ambient_channel.stop()
        self.step_channel.stop()
        self.event_channel.stop()
        self.environment_channel.stop()

        self.context = None
