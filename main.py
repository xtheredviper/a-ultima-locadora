import pygame
import settings as cfg

from scenes.store import (
    draw_store,
    draw_store_ui,
    get_obstacles
)

from scenes.cartridge_one import ClockScene
from scenes.cartridge_two import PhoneScene
from scenes.cartridge_three import ObserverScene

from scenes.endings import (
    draw_bad_ending,
    draw_good_ending,
    draw_bad_ending_ui,
    draw_good_ending_ui,
    draw_ending_menu_hint
)

from graphics.transitions import Transition

from game.audio import AudioManager
from game.sfx import SoundEffects
from game.player import Player
from game.state import GameState

from game.interactions import (
    get_nearby_object,
    draw_interaction_hint
)

from ui.dialogue import Dialogue
from ui.menu import MainMenu


# ========================================
# DIALOGUE THEME
# ========================================

def get_dialogue_stage(current_state, reality_stage):

    if current_state == GameState.STORE:
        return reality_stage

    elif current_state == GameState.CARTRIDGE_ONE:
        return "film"

    elif current_state == GameState.CARTRIDGE_TWO:
        return "vhs"

    elif current_state == GameState.CARTRIDGE_THREE:
        return "surveillance"

    return None


# ========================================
# SOUNDTRACK
# ========================================

def update_music(audio, current_state, reality_stage):

    if current_state == GameState.STORE:

        if reality_stage in (0, 3):
            audio.play("store_normal")
        else:
            audio.play("store_corrupted")

    elif current_state == GameState.CARTRIDGE_ONE:
        audio.play("hungry_clock")

    elif current_state == GameState.CARTRIDGE_TWO:
        audio.play("phone_exchange")

    elif current_state == GameState.CARTRIDGE_THREE:
        audio.play("observer")

    elif current_state == GameState.BAD_ENDING:
        audio.play("bad_ending", loop=True)

    elif current_state == GameState.GOOD_ENDING:
        audio.play("good_ending", loop=False)


# ========================================
# SOUND EFFECTS
# ========================================

def update_sound_effects(
    sfx,
    current_state,
    reality_stage,
    player,
    active_scene,
    ending_player,
    dialogue
):

    if current_state == GameState.STORE:

        context = (
            "store_normal"
            if reality_stage in (0, 3)
            else "store_corrupted"
        )

        sfx.update(
            context,
            player=player,
            movement_allowed=not dialogue.active
        )

    elif current_state in (
        GameState.CARTRIDGE_ONE,
        GameState.CARTRIDGE_TWO,
        GameState.CARTRIDGE_THREE
    ):

        blackout_active = (
            pygame.time.get_ticks()
            < active_scene.blackout_until
        )

        if blackout_active:
            sfx.update("blackout")
            return

        contexts = {
            GameState.CARTRIDGE_ONE: "hungry_clock",
            GameState.CARTRIDGE_TWO: "phone_exchange",
            GameState.CARTRIDGE_THREE: "observer"
        }

        sfx.update(
            contexts[current_state],
            player=active_scene.player,
            movement_allowed=(
                not dialogue.active
                and not active_scene.puzzle.solved
                and not active_scene.puzzle.failed
            )
        )

    elif current_state == GameState.BAD_ENDING:

        sfx.update(
            "bad_ending",
            player=ending_player,
            movement_allowed=True
        )

    elif current_state == GameState.GOOD_ENDING:
        sfx.update("good_ending")


# ========================================
# GUIDED CARTRIDGE INTERACTIONS
# ========================================

def handle_cartridge_input(
    active_scene,
    current_state,
    key,
    dialogue,
    sfx,
    investigated
):

    pending_investigation = None

    # FIRST CARTRIDGE
    # CLOCK MUST BE EXAMINED FIRST

    if (
        current_state == GameState.CARTRIDGE_ONE
        and not investigated["clock"]
        and key in (pygame.K_e, pygame.K_RETURN)
    ):

        nearby = active_scene.get_nearby_object()

        if nearby is None:
            return

        if nearby != "clock":

            dialogue.start([
                "Alguns objetos sobre a mesa...",
                "Mas ainda não sei para que servem.",
                "Aquele relógio parece importante.",
                "Melhor examiná-lo primeiro."
            ])

            sfx.play("dialogue")
            return

        if key != pygame.K_e:

            dialogue.start([
                "Preciso examinar o relógio primeiro.",
                "Vou pressionar E para interagir."
            ])

            sfx.play("dialogue")
            return

        pending_investigation = "clock"

    # SECOND CARTRIDGE
    # SIGN MUST BE READ FIRST

    elif (
        current_state == GameState.CARTRIDGE_TWO
        and not investigated["sign"]
        and key in (pygame.K_e, pygame.K_RETURN)
    ):

        nearby = active_scene.get_nearby_object()

        if nearby is None:
            return

        if nearby != "sign":

            dialogue.start([
                "Melhor não atender ainda...",
                "Não sei como esse lugar funciona.",
                "Talvez aquela placa na parede tenha alguma informação.",
                "Preciso examiná-la primeiro."
            ])

            sfx.play("dialogue")
            return

        if key != pygame.K_e:

            dialogue.start([
                "Preciso ler o que está escrito.",
                "Vou pressionar E para examinar a placa."
            ])

            sfx.play("dialogue")
            return

        pending_investigation = "sign"

    # SAVE PREVIOUS PUZZLE STATE

    previous_errors = active_scene.puzzle.errors
    previous_solved = active_scene.puzzle.solved

    previous_sequence = tuple(
        getattr(
            active_scene.puzzle,
            "player_sequence",
            []
        )
    )

    # EXECUTE ORIGINAL INTERACTION

    active_scene.handle_key(
        key,
        dialogue
    )

    # REGISTER INVESTIGATION

    if (
        pending_investigation is not None
        and dialogue.active
    ):

        investigated[pending_investigation] = True

    # CHECK UPDATED PUZZLE STATE

    current_errors = active_scene.puzzle.errors
    current_solved = active_scene.puzzle.solved

    current_sequence = tuple(
        getattr(
            active_scene.puzzle,
            "player_sequence",
            []
        )
    )

    if current_solved and not previous_solved:

        if current_state == GameState.CARTRIDGE_ONE:
            sfx.play("clock_mechanism")
        else:
            sfx.play("success")

    elif current_errors > previous_errors:
        sfx.play("error")

    elif current_sequence != previous_sequence:
        sfx.play("electronic")

    elif key == pygame.K_e and dialogue.active:
        sfx.play("select")

    elif key == pygame.K_RETURN and dialogue.active:
        sfx.play("dialogue")


# ========================================
# GAME SESSION
# ========================================

def play_game(window, audio, sfx):

    canvas = pygame.Surface(
        (cfg.WIDTH, cfg.HEIGHT)
    )

    clock = pygame.time.Clock()

    font = pygame.font.SysFont(
        "consolas", 24
    )

    title_font = pygame.font.SysFont(
        "consolas", 30, bold=True
    )

    ending_font = pygame.font.SysFont(
        "consolas", 44, bold=True
    )

    player = Player(192, 116)

    dialogue = Dialogue()

    obstacles = get_obstacles()

    transition = Transition()

    current_state = GameState.STORE
    next_state = None

    cartridge_states = (
        GameState.CARTRIDGE_ONE,
        GameState.CARTRIDGE_TWO,
        GameState.CARTRIDGE_THREE
    )

    ending_states = (
        GameState.BAD_ENDING,
        GameState.GOOD_ENDING
    )

    # NARRATIVE PROGRESSION

    cartridges_found = False
    exit_checked = False

    investigated = {
        "clock": False,
        "sign": False
    }

    reality_stage = 0

    clues = {}

    active_scene = None

    # BAD ENDING

    ending_player = Player(154, 116)

    loop_count = 0

    ending_obstacles = [
        pygame.Rect(0, 0, 104, 240),
        pygame.Rect(216, 0, 104, 240)
    ]

    # INITIAL AUDIO

    audio.play("store_normal")
    sfx.set_context("store_normal")
    sfx.play("select")

    # INTRODUCTION

    dialogue.start([
        "Meu primeiro turno de fechamento...",
        "Preciso conferir o estoque do depósito.",
        "Ele fica nos fundos da locadora.",
        "Depois disso, posso encerrar o expediente."
    ])

    # ========================================
    # GAME LOOP
    # ========================================

    while True:

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                return False

            if transition.active:
                continue

            if event.type != pygame.KEYDOWN:
                continue

            # RETURN TO MENU

            if (
                event.key == pygame.K_ESCAPE
                and current_state in ending_states
            ):

                audio.stop(fade_ms=0)
                sfx.set_context("menu")
                sfx.play("select")

                return True

            # ====================================
            # STORE STATE
            # ====================================

            if current_state == GameState.STORE:

                if event.key == pygame.K_e:

                    # ADVANCE DIALOGUE

                    if dialogue.active:

                        sfx.play("dialogue")
                        dialogue.advance()

                        if (
                            not dialogue.active
                            and next_state is not None
                        ):

                            current_state = next_state
                            next_state = None

                            # FIRST CARTRIDGE

                            if current_state == GameState.CARTRIDGE_ONE:

                                active_scene = ClockScene()

                                investigated["clock"] = False

                                dialogue.start([
                                    "Que lugar estranho...",
                                    "Não parece um jogo comum.",
                                    "Uma mesa de chá?",
                                    "E aquele relógio...",
                                    "Tem alguma coisa estranha nele.",
                                    "Talvez eu deva examiná-lo primeiro."
                                ])

                                audio.stop()
                                transition.start("film")

                            # SECOND CARTRIDGE

                            elif current_state == GameState.CARTRIDGE_TWO:

                                active_scene = PhoneScene(
                                    clues["time"]
                                )

                                investigated["sign"] = False

                                dialogue.start([
                                    "Uma central telefônica?",
                                    "Onde estão os funcionários?",
                                    "Esses telefones não param de tocar...",
                                    "Espera... Há uma placa naquela parede.",
                                    "Talvez ela tenha alguma informação importante.",
                                    "Melhor examiná-la antes de atender qualquer telefone."
                                ])

                                audio.stop()
                                transition.start("vhs")

                            # THIRD CARTRIDGE

                            elif current_state == GameState.CARTRIDGE_THREE:

                                active_scene = ObserverScene()

                                dialogue.start([
                                    "Uma sala de vigilância...",
                                    "Aquele olho de novo.",
                                    "Três monitores, três símbolos diferentes.",
                                    "Aquela voz no telefone estava tentando me dizer alguma coisa.",
                                    "Preciso examinar os monitores.",
                                    "Talvez exista uma ordem entre eles."
                                ])

                                audio.stop()
                                transition.start("surveillance")

                    else:

                        nearby = get_nearby_object(
                            player
                        )

                        # MYSTERIOUS CARTRIDGES

                        if nearby == "cartridges":

                            sfx.play("select")

                            if not cartridges_found:

                                cartridges_found = True

                                dialogue.start([
                                    "Três cartuchos? Parecem novinhos...",
                                    "Por que esconderiam isso aqui?",
                                    "Ah... os tais jogos amaldiçoados.",
                                    "Deve ser uma brincadeira com a funcionária nova.",
                                    "Uma partidinha não vai matar ninguém.",
                                    "Vou testá-los no console do balcão."
                                ])

                            elif reality_stage == 1:

                                if not exit_checked:

                                    dialogue.start([
                                        "Dois cartuchos restantes...",
                                        "Não quero jogar mais nada.",
                                        "Preciso tentar sair daqui primeiro.",
                                        "Vou verificar a porta de entrada."
                                    ])

                                else:

                                    dialogue.start([
                                        "Dois cartuchos restantes.",
                                        "Talvez um deles me ajude a sair.",
                                        "Preciso voltar ao console."
                                    ])

                            elif reality_stage == 2:

                                dialogue.start([
                                    "Só falta um.",
                                    "Preciso acabar com isso.",
                                    "Vou voltar ao console."
                                ])

                            elif reality_stage == 3:

                                dialogue.start([
                                    "São apenas cartuchos...",
                                    "Não quero tocá-los novamente.",
                                    "Preciso sair daqui."
                                ])

                            else:

                                dialogue.start([
                                    "Os três cartuchos misteriosos.",
                                    "Posso testá-los no console."
                                ])

                        # CONSOLE

                        elif nearby == "console":

                            sfx.play("electronic")

                            if not cartridges_found:

                                dialogue.start([
                                    "O console usado para testar jogos.",
                                    "Melhor conferir o estoque primeiro.",
                                    "O depósito fica nos fundos."
                                ])

                            elif reality_stage == 0:

                                dialogue.start([
                                    "Vamos ver o que tem nesses jogos...",
                                    "Estranho. Não tem nenhum título na etiqueta.",
                                    "Bom... vamos lá."
                                ])

                                next_state = (
                                    GameState.CARTRIDGE_ONE
                                )

                            elif reality_stage == 1:

                                if not exit_checked:

                                    dialogue.start([
                                        "Não quero jogar outro cartucho.",
                                        "Ainda posso tentar sair daqui.",
                                        "Preciso verificar a porta de entrada."
                                    ])

                                else:

                                    dialogue.start([
                                        "A porta está trancada.",
                                        "Tudo começou com aquele cartucho.",
                                        "Talvez os outros jogos tenham alguma resposta.",
                                        "Preciso lembrar daquele horário.",
                                        "Vamos ao segundo cartucho."
                                    ])

                                    next_state = (
                                        GameState.CARTRIDGE_TWO
                                    )

                            elif reality_stage == 2:

                                dialogue.start([
                                    "A locadora está cada vez mais estranha.",
                                    "Não posso ficar aqui.",
                                    "Aquela mensagem...",
                                    *clues["instruction"],
                                    "Preciso entender o que isso significa.",
                                    "O último cartucho."
                                ])

                                next_state = (
                                    GameState.CARTRIDGE_THREE
                                )

                            elif reality_stage == 3:

                                dialogue.start([
                                    "A televisão está desligada.",
                                    "Finalmente.",
                                    "Preciso tentar a porta de entrada."
                                ])

                        # EXIT DOOR

                        elif nearby == "exit":

                            sfx.play("select")

                            if reality_stage == 0:

                                dialogue.start([
                                    "Ainda preciso terminar meu trabalho.",
                                    "Tenho que conferir o estoque."
                                ])

                            elif reality_stage == 1:

                                if not exit_checked:

                                    exit_checked = True

                                    sfx.play("error")

                                    dialogue.start([
                                        "Não abre...",
                                        "Mas eu não tranquei a locadora.",
                                        "O que está acontecendo?",
                                        "Tudo começou quando joguei aquele cartucho.",
                                        "Talvez os outros jogos tenham alguma resposta.",
                                        "Preciso voltar ao console."
                                    ])

                                else:

                                    dialogue.start([
                                        "Continua trancada.",
                                        "Preciso descobrir como sair daqui.",
                                        "Ainda restam dois cartuchos."
                                    ])

                            elif reality_stage == 2:

                                dialogue.start([
                                    "Essa porta não estava assim.",
                                    "Por que existem outras iguais?",
                                    "Qual delas é a verdadeira?",
                                    "Preciso jogar o último cartucho."
                                ])

                            elif reality_stage == 3:

                                dialogue.start([
                                    "Abriu...",
                                    "Eu consigo sair.",
                                    "Nunca mais vou trabalhar no turno da noite."
                                ])

                                next_state = (
                                    GameState.GOOD_ENDING
                                )

            # ====================================
            # ACTIVE CARTRIDGES
            # ====================================

            elif current_state in cartridge_states:

                if (
                    pygame.time.get_ticks()
                    < active_scene.blackout_until
                ):

                    continue

                if dialogue.active:

                    if event.key == pygame.K_e:

                        sfx.play("dialogue")
                        dialogue.advance()

                else:

                    handle_cartridge_input(
                        active_scene,
                        current_state,
                        event.key,
                        dialogue,
                        sfx,
                        investigated
                    )

        # AUDIO UPDATE

        audio.update()

        # CINEMATIC TRANSITIONS

        if transition.active:

            if transition.finished():

                transition.clear()

            else:

                sfx.update(
                    f"transition_{transition.kind}"
                )

                transition.draw(window)

                pygame.display.flip()

                clock.tick(cfg.FPS)

                continue

        # ========================================
        # STORE UPDATE
        # ========================================

        if current_state == GameState.STORE:

            if not dialogue.active:
                player.move(obstacles)

        # ========================================
        # CARTRIDGE UPDATE
        # ========================================

        elif current_state in cartridge_states:

            blackout_active = (
                pygame.time.get_ticks()
                < active_scene.blackout_until
            )

            if not dialogue.active and not blackout_active:

                if active_scene.puzzle.solved:

                    # FIRST CARTRIDGE COMPLETED

                    if current_state == GameState.CARTRIDGE_ONE:

                        clues["time"] = "23:47"

                        reality_stage = 1
                        exit_checked = False

                        current_state = GameState.STORE

                        sfx.play("anomaly")

                        dialogue.start([
                            "Minha mão...",
                            "Está intacta?",
                            "Mas eu senti. Eu realmente senti.",
                            "Como isso é possível?",
                            "Era apenas um jogo...",
                            "Espera...",
                            "Eu tinha deixado a televisão desligada.",
                            "Não quero continuar aqui.",
                            "Preciso ir embora.",
                            "Vou tentar abrir a porta de entrada."
                        ])

                    # SECOND CARTRIDGE COMPLETED

                    elif current_state == GameState.CARTRIDGE_TWO:

                        clues["instruction"] = (
                            active_scene.message.copy()
                        )

                        reality_stage = 2

                        current_state = GameState.STORE

                        sfx.play("anomaly")

                        dialogue.start([
                            "Aquela voz... Era a minha voz.",
                            "Quem me imita...",
                            "Quem me esconde...",
                            "Quem me assiste...",
                            "O que isso significa?",
                            "Espera... O que aconteceu com a locadora?",
                            "Está tudo diferente...",
                            "Muito mais estranho do que antes.",
                            "Essas portas...",
                            "De onde vieram todas essas portas?",
                            "Antes só havia uma saída.",
                            "Agora nem sei qual delas é a verdadeira.",
                            "Meu Deus...",
                            "Tem alguma coisa me observando naquela televisão.",
                            "Resta apenas um cartucho.",
                            "Preciso voltar ao console.",
                            "Preciso acabar com isso."
                        ])

                    # THIRD CARTRIDGE COMPLETED

                    elif current_state == GameState.CARTRIDGE_THREE:

                        reality_stage = 3

                        current_state = GameState.STORE

                        sfx.play("electronic")

                        dialogue.start([
                            "Silêncio...",
                            "A televisão desligou.",
                            "As outras portas desapareceram.",
                            "Tudo parece normal novamente.",
                            "Será que acabou?",
                            "Talvez agora a porta esteja destrancada.",
                            "Preciso sair daqui.",
                            "Vou tentar abrir a porta mais uma vez."
                        ])

                    active_scene = None

                # PUZZLE FAILED

                elif active_scene.puzzle.failed:

                    current_state = GameState.BAD_ENDING

                    active_scene = None

                    loop_count = 0

                    ending_player.rect.topleft = (
                        154, 116
                    )

                    sfx.play("anomaly")

                else:

                    active_scene.update()

        # ========================================
        # BAD ENDING UPDATE
        # ========================================

        elif current_state == GameState.BAD_ENDING:

            ending_player.move(
                ending_obstacles
            )

            if ending_player.rect.top <= cfg.WALL_SIZE:

                ending_player.rect.bottom = (
                    cfg.HEIGHT - cfg.WALL_SIZE - 2
                )

                loop_count += 1

                sfx.play("anomaly")

            elif (
                ending_player.rect.bottom
                >= cfg.HEIGHT - cfg.WALL_SIZE
            ):

                ending_player.rect.top = (
                    cfg.WALL_SIZE + 2
                )

                loop_count += 1

                sfx.play("anomaly")

        # SYNCHRONIZE AUDIO

        update_music(
            audio,
            current_state,
            reality_stage
        )

        update_sound_effects(
            sfx,
            current_state,
            reality_stage,
            player,
            active_scene,
            ending_player,
            dialogue
        )

        # ========================================
        # GAME RENDERING
        # ========================================

        if current_state == GameState.STORE:

            draw_store(
                canvas,
                stage=reality_stage,
                player=player
            )

            player.draw(canvas)

        elif current_state in cartridge_states:

            active_scene.draw(canvas)

        elif current_state == GameState.BAD_ENDING:

            draw_bad_ending(
                canvas,
                ending_player,
                loop_count
            )

        elif current_state == GameState.GOOD_ENDING:

            draw_good_ending(
                canvas,
                player
            )

        # SCALE PIXEL ART

        scaled_canvas = pygame.transform.scale(
            canvas,
            window.get_size()
        )

        window.blit(
            scaled_canvas,
            (0, 0)
        )

        # HIGH-RESOLUTION INTERFACE

        if current_state == GameState.STORE:

            draw_store_ui(
                window,
                stage=reality_stage
            )

            if not dialogue.active:

                draw_interaction_hint(
                    window,
                    player,
                    font,
                    stage=reality_stage
                )

        elif current_state in cartridge_states:

            active_scene.draw_ui(
                window,
                font,
                dialogue
            )

        elif current_state == GameState.BAD_ENDING:

            draw_bad_ending_ui(
                window,
                font,
                title_font,
                loop_count
            )

        elif current_state == GameState.GOOD_ENDING:

            draw_good_ending_ui(
                window,
                font,
                title_font,
                ending_font
            )

            draw_ending_menu_hint(window)

        # DIALOGUE RENDERING

        show_dialogue = True

        if current_state in cartridge_states:

            if (
                pygame.time.get_ticks()
                < active_scene.blackout_until
            ):

                show_dialogue = False

        if show_dialogue:

            dialogue.draw(
                window,
                stage=get_dialogue_stage(
                    current_state,
                    reality_stage
                )
            )

        pygame.display.flip()

        clock.tick(cfg.FPS)


# ========================================
# APPLICATION ENTRY POINT
# ========================================

def main():

    pygame.mixer.pre_init(
        frequency=48000,
        size=-16,
        channels=2,
        buffer=1024
    )

    pygame.init()

    window = pygame.display.set_mode(
        (
            cfg.WINDOW_WIDTH,
            cfg.WINDOW_HEIGHT
        )
    )

    pygame.display.set_caption(
        cfg.TITLE
    )

    audio = AudioManager()

    sfx = SoundEffects()

    try:

        while True:

            sfx.set_context("menu")

            audio.play("store_normal")

            menu = MainMenu(window)

            start_game = menu.run()

            if not start_game:
                break

            return_to_menu = play_game(
                window,
                audio,
                sfx
            )

            if not return_to_menu:
                break

    finally:

        sfx.shutdown()
        audio.shutdown()
        pygame.quit()


if __name__ == "__main__":

    main()