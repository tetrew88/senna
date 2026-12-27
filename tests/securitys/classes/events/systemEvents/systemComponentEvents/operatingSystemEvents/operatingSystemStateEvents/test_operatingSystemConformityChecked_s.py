"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemStateEvents.operatingSystemConformityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_operatingSystemConformityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the OperatingSystemConformityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = OperatingSystemConformityChecked
    target = OperatingSystemTarget()
