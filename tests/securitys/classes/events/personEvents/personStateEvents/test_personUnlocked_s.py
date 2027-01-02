"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personStateEvents.personUnlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_personUnlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonUnlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonUnlocked
    target = PersonTarget()
