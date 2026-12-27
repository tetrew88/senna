"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemStateEvents.systemStateEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemStateEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemStateEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemStateEvent
    target = SystemTarget()
