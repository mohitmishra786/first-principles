import unittest

from jobs import Jobs


class Contract(unittest.TestCase):
    def test_reject_and_drain(self):
        q = Jobs()
        for job in "ABC":
            self.assertIs(q.offer(job), True)
        self.assertIs(q.offer("D"), False)
        self.assertEqual([q.take() for _ in range(3)], list("ABC"))
        with self.assertRaises(IndexError):
            q.take()

    def test_one_and_reuse(self):
        q = Jobs(1)
        for job in [None, False, 0, "again"]:
            with self.assertRaises(IndexError):
                q.take()
            self.assertIs(q.offer(job), True)
            self.assertIs(q.offer("extra"), False)
            self.assertIs(q.take(), job)

    def test_interleave(self):
        q = Jobs(2)
        q.offer(1)
        q.offer(2)
        self.assertEqual(q.take(), 1)
        self.assertTrue(q.offer(3))
        self.assertEqual([q.take(), q.take()], [2, 3])

    def test_invalid(self):
        for size in [0, -1, True, 1.5, None, "3"]:
            with self.subTest(size=size), self.assertRaises(ValueError):
                Jobs(size)


if __name__ == "__main__":
    unittest.main()
