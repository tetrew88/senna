"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorStateEvents.modMonitorUnlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_modMonitorUnlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModMonitorUnlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModMonitorUnlocked
    target = ModMonitorTarget()
