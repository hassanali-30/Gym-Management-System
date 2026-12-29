import unittest

from gym_system import Admin


class GymDataIntegrityTests(unittest.TestCase):
    def test_duplicate_usernames_are_rejected(self):
        admin = Admin("admin")
        trainers = []
        members = []

        self.assertTrue(admin.add_trainer(trainers, "trainer-1"))
        self.assertFalse(admin.add_trainer(trainers, "trainer-1"))
        self.assertEqual([trainer.username for trainer in trainers], ["trainer-1"])

        self.assertTrue(admin.add_member(members, "member-1", 24, "strength"))
        self.assertFalse(admin.add_member(members, "member-1", 30, "cardio"))
        self.assertEqual([member.username for member in members], ["member-1"])
        self.assertEqual(members[0].goal, "strength")

    def test_invalid_member_age_and_goal_are_rejected(self):
        admin = Admin("admin")
        members = []

        self.assertFalse(admin.add_member(members, "member-1", 0, "strength"))
        self.assertFalse(admin.add_member(members, "member-2", -1, "strength"))
        self.assertFalse(admin.add_member(members, "member-3", "24", "strength"))
        self.assertFalse(admin.add_member(members, "member-4", 24, "   "))
        self.assertEqual(members, [])

    def test_blank_usernames_are_rejected(self):
        admin = Admin("admin")
        trainers = []
        members = []

        self.assertFalse(admin.add_trainer(trainers, "   "))
        self.assertFalse(admin.add_member(members, "", 20, "fitness"))
        self.assertEqual(trainers, [])
        self.assertEqual(members, [])


if __name__ == "__main__":
    unittest.main()
