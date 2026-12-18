import io
import unittest
from unittest.mock import patch

import hangman


class TestHangman(unittest.TestCase):
    def test_predefined_words_and_limit(self) -> None:
        self.assertEqual(len(hangman.WORDS), 5)
        self.assertEqual(hangman.MAX_INCORRECT_GUESSES, 6)

    def test_format_word_progress(self) -> None:
        self.assertEqual(hangman.format_word_progress("python", []), "_ _ _ _ _ _")
        self.assertEqual(hangman.format_word_progress("python", ["p", "o"]), "p _ _ _ o _")

    def test_is_word_guessed(self) -> None:
        self.assertFalse(hangman.is_word_guessed("code", ["c", "o"]))
        self.assertTrue(hangman.is_word_guessed("code", ["c", "o", "d", "e"]))

    def test_win_game_with_invalid_and_repeated_inputs(self) -> None:
        inputs = iter(["", "1", "ab", "c", "c", "O", "d", "e"])
        with patch("hangman.random.choice", return_value="code"), \
             patch("builtins.input", side_effect=inputs), \
             patch("sys.stdout", new_callable=io.StringIO) as stdout:
            won = hangman.play_hangman(words=["code"], max_incorrect=6)

        output = stdout.getvalue()
        self.assertTrue(won)
        self.assertIn("Invalid input", output)
        self.assertIn("already guessed 'c'", output)
        self.assertIn("Congratulations! You guessed the word 'code'!", output)

    def test_lose_game_after_six_incorrect_guesses(self) -> None:
        inputs = iter(["a", "b", "c", "d", "e", "f"])
        with patch("hangman.random.choice", return_value="python"), \
             patch("builtins.input", side_effect=inputs), \
             patch("sys.stdout", new_callable=io.StringIO) as stdout:
            won = hangman.play_hangman(words=["python"], max_incorrect=6)

        output = stdout.getvalue()
        self.assertFalse(won)
        self.assertIn("Game over! You ran out of guesses. The word was 'python'.", output)


if __name__ == "__main__":
    unittest.main()
