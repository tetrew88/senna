"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessStateEvents.personAccessUnlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAccessUnlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAccessUnlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAccessUnlocked
    target = PersonAccessTarget()
