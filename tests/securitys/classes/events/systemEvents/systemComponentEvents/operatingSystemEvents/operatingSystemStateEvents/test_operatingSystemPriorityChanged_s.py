"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemStateEvents.operatingSystemPriorityChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_operatingSystemPriorityChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the OperatingSystemPriorityChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = OperatingSystemPriorityChanged
    target = OperatingSystemTarget()
