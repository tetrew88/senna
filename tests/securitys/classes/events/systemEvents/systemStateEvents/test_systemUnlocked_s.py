"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemStateEvents.systemUnlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemUnlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemUnlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemUnlocked
    target = SystemTarget()
