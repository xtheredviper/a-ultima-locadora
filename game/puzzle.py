
class Puzzle:

    def __init__(self, correct_answer, max_attempts=2):

        self.correct_answer = correct_answer
        self.max_attempts = max_attempts
        self.attempts = max_attempts

        self.solved = False
        self.failed = False

    def submit(self, answer):

        if self.solved or self.failed:
            return None

        if answer == self.correct_answer:

            self.solved = True
            return "correct"

        self.attempts -= 1

        if self.attempts <= 0:

            self.failed = True
            return "failed"

        return "retry"

    @property
    def errors(self):

        return self.max_attempts - self.attempts


class SequencePuzzle:

    def __init__(self, correct_sequence, max_attempts=2):

        self.correct_sequence = list(correct_sequence)

        self.max_attempts = max_attempts
        self.attempts = max_attempts

        self.player_sequence = []

        self.solved = False
        self.failed = False

    def submit(self, answer):

        if self.solved or self.failed:
            return None

        # Ignore already completed actions
        if answer in self.player_sequence:
            return None

        # Identify the expected next action
        expected_answer = self.correct_sequence[
            len(self.player_sequence)
        ]

        # Correct action
        if answer == expected_answer:

            self.player_sequence.append(answer)

            if self.player_sequence == self.correct_sequence:

                self.solved = True
                return "correct"

            return "progress"

        # Incorrect action
        self.attempts -= 1

        # Reset the entire sequence
        self.player_sequence.clear()

        if self.attempts <= 0:

            self.failed = True
            return "failed"

        return "retry"

    @property
    def errors(self):

        return self.max_attempts - self.attempts

    @property
    def progress(self):

        return len(self.player_sequence)

    def is_completed(self, answer):

        return answer in self.player_sequence
