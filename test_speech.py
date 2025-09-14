import unittest
import speech

class TestSpeech(unittest.TestCase):
    def test_speak_function(self):
        self.assertTrue(callable(speech.speak))

    def test_listen_function(self):
        self.assertTrue(callable(speech.listen))

if __name__ == "__main__":
    unittest.main()
