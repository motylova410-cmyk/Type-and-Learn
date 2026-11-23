import unittest

from typeandlearn_app.sentences import split_sentences


class SplitSentencesTests(unittest.TestCase):
    def test_two_sentences_keep_their_punctuation(self):
        result = split_sentences("Ahoj. Jak se máš?")

        self.assertEqual(result, ["Ahoj.", "Jak se máš?"])

    def test_abbreviation_does_not_end_a_sentence(self):
        result = split_sentences("Např. dnes prší. Zítra ne.")

        self.assertEqual(result, ["Např. dnes prší.", "Zítra ne."])

    def test_another_abbreviation_does_not_end_a_sentence(self):
        result = split_sentences("Je to zkratka, tj. krátký zápis. Hotovo.")

        self.assertEqual(result, ["Je to zkratka, tj. krátký zápis.", "Hotovo."])

    def test_decimal_point_does_not_end_a_sentence(self):
        result = split_sentences("Cena je 3.14 Kč. Hotovo!")

        self.assertEqual(result, ["Cena je 3.14 Kč.", "Hotovo!"])

    def test_blank_text_is_rejected(self):
        for text in ("", "  \n  "):
            with self.subTest(text=text):
                with self.assertRaises(ValueError):
                    split_sentences(text)

    def test_text_without_final_punctuation_is_not_lost(self):
        result = split_sentences("Ahoj. Druhá věta")

        self.assertEqual(result, ["Ahoj.", "Druhá věta"])

    def test_line_breaks_and_repeated_spaces_become_single_spaces(self):
        result = split_sentences("  Ahoj,\n  jak   se máš?  ")

        self.assertEqual(result, ["Ahoj, jak se máš?"])


if __name__ == "__main__":
    unittest.main()
