"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modStateEvents.modLocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_modLocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModLocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModLocked
    target = ModTarget()
