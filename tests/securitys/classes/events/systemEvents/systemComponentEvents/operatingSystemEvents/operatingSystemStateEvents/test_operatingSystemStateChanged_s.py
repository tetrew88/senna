"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemStateEvents.operatingSystemStateChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_operatingSystemStateChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the OperatingSystemStateChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = OperatingSystemStateChanged
    target = OperatingSystemTarget()
