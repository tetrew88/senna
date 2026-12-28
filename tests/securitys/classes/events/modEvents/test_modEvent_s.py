"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_modEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModEvent
    target = ModTarget()
