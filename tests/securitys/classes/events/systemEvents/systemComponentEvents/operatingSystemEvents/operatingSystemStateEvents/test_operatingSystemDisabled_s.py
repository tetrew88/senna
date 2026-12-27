"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemStateEvents.operatingSystemDisabled import *
from tests.commons.commonTargetEventTests_s import *

class Test_operatingSystemDisabled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the OperatingSystemDisabled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = OperatingSystemDisabled
    target = OperatingSystemTarget()
