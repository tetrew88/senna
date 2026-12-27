"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemStateEvents.operatingSystemUnlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_operatingSystemUnlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the OperatingSystemUnlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = OperatingSystemUnlocked
    target = OperatingSystemTarget()
