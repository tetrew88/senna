"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modStateEvents.modUnlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_modUnlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModUnlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModUnlocked
    target = ModTarget()
