
from pathlib import Path

import pygame


# ========================================
# AUDIO DIRECTORIES
# ========================================

AUDIO_PATH = (
    Path(__file__).resolve().parent.parent
    / "assets"
    / "audio"
)

MUSIC_PATH = AUDIO_PATH / "music"
SFX_PATH = AUDIO_PATH / "sfx"


# ========================================
# SOUNDTRACK REGISTRY
# ========================================

MUSIC_TRACKS = {
    "store_normal": "Aisle 4 at 11 PM (Menu).wav",

    "store_corrupted": "Corrupted Rental 1996.wav",

    "hungry_clock": (
        "Gramophone At Midnight "
        "(Twisted Music Box Lofi).wav"
    ),

    "phone_exchange": "twisted dark synth pads.wav",

    "observer": (
        "Unsettling Dystopian "
        "Surveillance Ambient.wav"
    ),

    "bad_ending": "Corridor Of Faded VHS.wav",

    "good_ending": "Lo-Fi Safe Room Sunrise.wav"
}


# ========================================
# AUDIO CONFIGURATION
# ========================================

DEFAULT_MUSIC_VOLUME = 0.45

FADE_IN_DURATION = 450
FADE_OUT_DURATION = 300


# ========================================
# AUDIO MANAGER
# ========================================

class AudioManager:

    def __init__(self):

        self.enabled = False

        self.current_track = None

        self.music_volume = DEFAULT_MUSIC_VOLUME

        self.fade_started_at = None
        self.fade_duration = 0
        self.fade_start_volume = 0

        self.initialize()

    # INITIALIZATION

    def initialize(self):

        try:

            if pygame.mixer.get_init() is None:

                pygame.mixer.init(
                    frequency=48000,
                    size=-16,
                    channels=2,
                    buffer=1024
                )

            self.enabled = True

            pygame.mixer.music.set_volume(
                self.music_volume
            )

            print("[AUDIO] Initialized successfully.")

        except pygame.error as error:

            self.enabled = False

            print(
                f"[AUDIO] Initialization failed: {error}"
            )

    # ========================================
    # PLAY MUSIC
    # ========================================

    def play(self, track_name, loop=True):

        if not self.enabled:
            return

        # Prevent the same music from restarting
        # on every frame of the game.

        if self.current_track == track_name:

            if self.fade_started_at is not None:

                self.fade_started_at = None

                pygame.mixer.music.set_volume(
                    self.music_volume
                )

            return

        filename = MUSIC_TRACKS.get(track_name)

        if filename is None:

            print(
                f"[AUDIO] Unknown track: {track_name}"
            )

            return

        path = MUSIC_PATH / filename

        # Stop previous music

        pygame.mixer.music.stop()

        self.fade_started_at = None

        self.current_track = track_name

        # Check if the requested file exists

        if not path.exists():

            print(
                f"[AUDIO] File not found: {path}"
            )

            return

        try:

            pygame.mixer.music.load(
                str(path)
            )

            pygame.mixer.music.set_volume(
                self.music_volume
            )

            # -1: infinite loop
            #  0: play once

            loops = -1 if loop else 0

            pygame.mixer.music.play(
                loops=loops,
                fade_ms=FADE_IN_DURATION
            )

            print(
                f"[AUDIO] Playing: {track_name}"
            )

        except (pygame.error, OSError) as error:

            print(
                f"[AUDIO] Playback failed: {error}"
            )

    # ========================================
    # VOLUME CONTROL
    # ========================================

    def set_music_volume(self, volume):

        self.music_volume = max(
            0.0,
            min(1.0, volume)
        )

        if self.enabled:

            if self.fade_started_at is None:

                pygame.mixer.music.set_volume(
                    self.music_volume
                )

    # ========================================
    # STOP MUSIC
    # ========================================

    def stop(self, fade_ms=FADE_OUT_DURATION):

        if not self.enabled:
            return

        if self.current_track is None:
            return

        # Immediate stop

        if fade_ms <= 0:

            pygame.mixer.music.stop()

            self.current_track = None
            self.fade_started_at = None

            return

        # Avoid restarting a fade already in progress

        if self.fade_started_at is not None:
            return

        # Start a non-blocking fade

        self.fade_started_at = (
            pygame.time.get_ticks()
        )

        self.fade_duration = fade_ms

        self.fade_start_volume = (
            pygame.mixer.music.get_volume()
        )

    # ========================================
    # UPDATE AUDIO
    # ========================================

    def update(self):

        if not self.enabled:
            return

        if self.fade_started_at is None:
            return

        elapsed = (
            pygame.time.get_ticks()
            - self.fade_started_at
        )

        progress = min(
            1.0,
            elapsed / self.fade_duration
        )

        # Gradually reduce the music volume

        volume = (
            self.fade_start_volume
            * (1.0 - progress)
        )

        pygame.mixer.music.set_volume(
            volume
        )

        # Finish fade

        if progress >= 1.0:

            pygame.mixer.music.stop()

            self.current_track = None
            self.fade_started_at = None

            pygame.mixer.music.set_volume(
                self.music_volume
            )

    # ========================================
    # CLEANUP
    # ========================================

    def shutdown(self):

        if self.enabled:

            self.stop(fade_ms=0)
