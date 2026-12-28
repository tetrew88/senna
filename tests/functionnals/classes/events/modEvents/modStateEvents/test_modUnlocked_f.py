"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modStateEvents.modUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_modUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModUnlocked
    target = ModTarget()
