import unittest
import time
from Audio_to_Transcript import Audio_to_Text, WAV_Converter

class Test_Speed(unittest.TestCase):
    def test_example(self):
        self.assertEqual(1, int("1"))

    def test_time_before_operation(self):
        """Tests the time it takes to prepare the 'Parakeet-v3' model.
        \nThe test succeeds if it takes less than 10 seconds to load the model specifically.
        """
        AtT = Audio_to_Text()

        start_time = time.time()

        AtT.prep_model()

        end_time  = time.time()      

        prep_time = end_time - start_time
        print(prep_time)

        self.assertLessEqual(prep_time, 10)
