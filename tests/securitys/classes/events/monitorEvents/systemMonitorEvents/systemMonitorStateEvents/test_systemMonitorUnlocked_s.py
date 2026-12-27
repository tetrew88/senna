"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorStateEvents.systemMonitorUnlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemMonitorUnlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemMonitorUnlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemMonitorUnlocked
    target = SystemMonitorTarget()
