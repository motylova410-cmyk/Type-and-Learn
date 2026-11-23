from django.test import Client, TestCase
from django.contrib.staticfiles import finders


LESSON_TEXT = "Ranní slunce svítí jasně. Večer je obloha tmavá."


class InputPageTests(TestCase):
    def test_home_shows_text_form(self):
        response = self.client.get("/")

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Vlož svůj text")
        self.assertContains(response, "Vytvořit lekci")

    def test_blank_text_stays_on_input_page_with_error(self):
        response = self.client.post("/start/", {"text": "   "})

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Vložte prosím text")
        self.assertNotIn("sentences", self.client.session)

    def test_valid_text_starts_first_round(self):
        response = self.client.post("/start/", {"text": LESSON_TEXT})

        self.assertRedirects(response, "/practice/")
        self.assertEqual(self.client.session["sentences"], ["Ranní slunce svítí jasně", "Večer je obloha tmavá"])
        self.assertEqual(self.client.session["current_index"], 0)

        practice = self.client.get("/practice/")
        self.assertContains(practice, "Ranní slunce svítí jasně")
        self.assertContains(practice, "Kolo 1 ze 2")
        self.assertContains(practice, "Opiš tento úryvek")

    def test_long_text_starts_lesson_only_from_short_excerpts(self):
        source = (
            "Ženský cyklus ovlivňuje fyzické tělo ženy. "
            "Tyto procesy jsou cyklické a pravidelné. "
            "Nov a úplněk reprezentují menstruaci a ovulaci."
        )

        response = self.client.post("/start/", {"text": source})

        self.assertRedirects(response, "/practice/")
        excerpts = self.client.session["sentences"]
        self.assertLessEqual(len(excerpts), 5)
        for excerpt in excerpts:
            self.assertGreaterEqual(len(excerpt.split()), 3)
            self.assertLessEqual(len(excerpt.split()), 5)
            self.assertIn(excerpt, source)

    def test_two_word_text_stays_on_input_page(self):
        response = self.client.post("/start/", {"text": "Ahoj všichni."})

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "alespoň o třech slovech")
        self.assertNotIn("sentences", self.client.session)

    def test_practice_without_lesson_returns_to_input(self):
        response = self.client.get("/practice/")

        self.assertRedirects(response, "/")

    def test_older_active_lesson_without_id_still_opens_and_handles_error(self):
        self.client.post("/start/", {"text": LESSON_TEXT})
        session = self.client.session
        del session["lesson_id"]
        session.save()

        self.assertContains(self.client.get("/practice/"), "Ranní slunce svítí jasně")
        self.assertIn("lesson_id", self.client.session)

        session = self.client.session
        del session["lesson_id"]
        session.save()
        self.assertContains(
            self.client.post("/complete/", {"typed_text": "chyba"}),
            "Úryvek ještě není správně opsaný",
        )

    def test_done_page_during_active_lesson_keeps_timer(self):
        self.client.post("/start/", {"text": LESSON_TEXT})
        self.assertRedirects(self.client.get("/done/"), "/practice/")

    def test_new_lesson_discards_current_lesson(self):
        self.client.post("/start/", {"text": LESSON_TEXT})
        self.assertIn("lesson_id", self.client.session)

        response = self.client.post("/reset/")

        self.assertRedirects(response, "/")
        self.assertNotIn("sentences", self.client.session)
        self.assertNotIn("current_index", self.client.session)
        self.assertNotIn("lesson_id", self.client.session)
        self.assertRedirects(self.client.get("/practice/"), "/")

    def test_wrong_text_does_not_advance_round(self):
        self.client.post("/start/", {"text": LESSON_TEXT})

        response = self.client.post("/complete/", {"typed_text": "Ahoy."})

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Úryvek ještě není správně opsaný")
        self.assertContains(response, 'value="Ahoy."')
        self.assertEqual(self.client.session["current_index"], 0)

    def test_correct_text_advances_to_next_round(self):
        self.client.post("/start/", {"text": LESSON_TEXT})

        response = self.client.post("/complete/", {"typed_text": "Ranní slunce svítí jasně"})

        self.assertRedirects(response, "/practice/")
        self.assertEqual(self.client.session["current_index"], 1)
        self.assertContains(self.client.get("/practice/"), "Večer je obloha tmavá")

    def test_final_round_clears_lesson_and_shows_completion(self):
        self.client.post("/start/", {"text": "Český jazyk je krásný."})

        response = self.client.post("/complete/", {"typed_text": "Český jazyk je krásný"})

        self.assertRedirects(response, "/done/")
        self.assertNotIn("sentences", self.client.session)
        self.assertNotIn("current_index", self.client.session)
        self.assertContains(self.client.get("/done/"), "Lekce dokončena")

    def test_final_round_shows_elapsed_time_from_keystrokes(self):
        self.client.post("/start/", {"text": "Český jazyk je krásný."})

        response = self.client.post(
            "/complete/", {"typed_text": "Český jazyk je krásný", "elapsed_ms": "65000"}
        )

        self.assertRedirects(response, "/done/")
        self.assertContains(self.client.get("/done/"), "1:05")

    def test_missing_or_invalid_elapsed_time_does_not_block_completion(self):
        for elapsed in (None, "nan", "-1", "86400001"):
            with self.subTest(elapsed=elapsed):
                self.client.post("/start/", {"text": "Český jazyk je krásný."})
                data = {"typed_text": "Český jazyk je krásný"}
                if elapsed is not None:
                    data["elapsed_ms"] = elapsed

                self.assertRedirects(self.client.post("/complete/", data), "/done/")
                self.assertNotContains(self.client.get("/done/"), "Čas lekce")

    def test_completion_without_lesson_returns_to_input(self):
        response = self.client.post("/complete/", {"typed_text": "Ahoj."})

        self.assertRedirects(response, "/")

    def test_html_looking_text_is_displayed_as_text(self):
        self.client.post("/start/", {"text": "Text <b>tučný</b> zůstává."})

        response = self.client.get("/practice/")

        self.assertContains(response, "Text &lt;b&gt;tučný&lt;/b&gt; zůstává")
        self.assertNotContains(response, "Text <b>tučný</b> zůstává")

    def test_completion_form_requires_csrf_token(self):
        browser = Client(enforce_csrf_checks=True)
        browser.get("/")
        browser.post(
            "/start/",
            {"text": "Český jazyk je krásný."},
            HTTP_X_CSRFTOKEN=browser.cookies["csrftoken"].value,
        )

        response = browser.post("/complete/", {"typed_text": "Český jazyk je krásný"})

        self.assertEqual(response.status_code, 403)
        self.assertEqual(browser.session["current_index"], 0)

        accepted = browser.post(
            "/complete/",
            {"typed_text": "Český jazyk je krásný"},
            HTTP_X_CSRFTOKEN=browser.cookies["csrftoken"].value,
        )
        self.assertRedirects(accepted, "/done/")

    def test_keyboard_guide_is_shown_only_while_typing(self):
        self.client.post("/start/", {"text": "Ahoj. Jak se máš?"})

        practice = self.client.get("/practice/")

        self.assertContains(practice, "/static/typeandlearn_app/keyboard-guide.svg")
        self.assertContains(practice, 'alt="Česká klávesnice QWERTZ s barevným prstokladem"')
        self.assertIsNotNone(finders.find("typeandlearn_app/keyboard-guide.svg"))
        self.assertNotContains(self.client.get("/"), "keyboard-guide.svg")
        self.client.post("/reset/")
        self.assertNotContains(self.client.get("/done/"), "keyboard-guide.svg")
