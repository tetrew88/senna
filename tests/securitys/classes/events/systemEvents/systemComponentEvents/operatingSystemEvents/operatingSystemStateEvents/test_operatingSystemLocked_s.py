"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemStateEvents.operatingSystemLocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_operatingSystemLocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the OperatingSystemLocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = OperatingSystemLocked
    target = OperatingSystemTarget()
