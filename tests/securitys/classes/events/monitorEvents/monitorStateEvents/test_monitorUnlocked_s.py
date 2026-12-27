"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorStateEvents.monitorUnlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_monitorUnlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MonitorUnlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MonitorUnlocked
    target = MonitorTarget()
