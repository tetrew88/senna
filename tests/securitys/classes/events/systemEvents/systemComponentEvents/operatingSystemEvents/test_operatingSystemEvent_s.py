"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_operatingSystemEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the OperatingSystemEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = OperatingSystemEvent
    target = OperatingSystemTarget()
