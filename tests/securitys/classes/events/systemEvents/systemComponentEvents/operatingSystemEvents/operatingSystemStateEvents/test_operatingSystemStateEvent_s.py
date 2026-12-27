"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemStateEvents.operatingSystemStateEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_operatingSystemStateEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the OperatingSystemStateEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = OperatingSystemStateEvent
    target = OperatingSystemTarget()
