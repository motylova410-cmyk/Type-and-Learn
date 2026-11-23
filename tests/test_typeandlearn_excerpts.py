import unittest

from typeandlearn_app.excerpts import select_excerpts


SAMPLE = (
    "Stejně jako se mění roční období, mění se i ženský cyklus, který "
    "ovlivňuje nejen fyzické tělo ženy, ale i emoční procesy, které v ženách "
    "nastávají. Tyto procesy jsou cyklické, pravidelné a jsou spjaty s "
    "fázemi Měsíce. Nov a úplněk reprezentují menstruaci a ovulaci. "
    "Mezi nimi nastávají dvě mezifáze, kdy Měsíc přibývá a ubývá, stejně "
    "jako máme fázi předovulační a poovulační. Jsou to tedy čtyři "
    "charakteristické fáze, kterým se jednotlivě budeme postupně věnovat "
    "v sérii článků."
)


class SelectExcerptsTests(unittest.TestCase):
    def test_short_input_becomes_one_round_without_end_punctuation(self):
        self.assertEqual(select_excerpts("Český jazyk je krásný."), ["Český jazyk je krásný"])

    def test_blank_or_two_word_input_is_rejected(self):
        for text in ("", "  ", "Ahoj všichni.", "Les – louka", "( ( ("):
            with self.subTest(text=text), self.assertRaises(ValueError):
                select_excerpts(text)

    def test_three_words_are_accepted_even_with_preposition_or_commas(self):
        self.assertEqual(select_excerpts("Na stole leží."), ["Na stole leží"])
        self.assertEqual(select_excerpts("Les, louka, pole."), ["Les, louka, pole"])

    def test_three_one_word_sentences_are_accepted(self):
        self.assertEqual(select_excerpts("Ahoj. Ano. Dobře."), ["Ahoj. Ano. Dobře"])

    def test_repeated_sentence_does_not_create_duplicate_rounds(self):
        self.assertEqual(select_excerpts("Máma vaří oběd. Máma vaří oběd."), ["Máma vaří oběd"])

    def test_sample_produces_short_source_ordered_excerpts_about_multiple_themes(self):
        result = select_excerpts(SAMPLE)
        source = " ".join(SAMPLE.split())

        self.assertGreaterEqual(len(result), 1)
        self.assertLessEqual(len(result), 5)
        end_of_previous = 0
        for excerpt in result:
            self.assertGreaterEqual(len(excerpt.split()), 3)
            self.assertLessEqual(len(excerpt.split()), 5)
            position = source.find(excerpt, end_of_previous)
            self.assertGreaterEqual(position, end_of_previous)
            end_of_previous = position + len(excerpt)

        themes = ("cyklus", "procesy", "menstruaci", "ovulaci", "fáze")
        self.assertGreaterEqual(sum(theme in " ".join(result).lower() for theme in themes), 2)

    def test_one_long_sentence_can_produce_multiple_nonoverlapping_rounds(self):
        text = "Ženský cyklus ovlivňuje fyzické tělo ženy a pravidelné procesy souvisejí s různými fázemi měsíce."

        result = select_excerpts(text)

        self.assertGreaterEqual(len(result), 2)
        self.assertLessEqual(len(result), 5)

    def test_limit_can_reduce_number_of_rounds(self):
        self.assertEqual(len(select_excerpts(SAMPLE, limit=2)), 2)

    def test_sample_keeps_related_terms_together_and_avoids_dangling_pronoun(self):
        result = select_excerpts(SAMPLE)

        self.assertIn("menstruaci a ovulaci", " ".join(result))
        self.assertIn("čtyři charakteristické fáze", " ".join(result))
        self.assertFalse(any(excerpt.lower().startswith("nimi ") for excerpt in result))
        self.assertFalse(any(excerpt.lower().startswith("to tedy ") for excerpt in result))
        self.assertFalse(any("," in excerpt for excerpt in result))


if __name__ == "__main__":
    unittest.main()
