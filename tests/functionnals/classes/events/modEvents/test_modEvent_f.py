"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_modEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModEvent
    target = ModTarget()
