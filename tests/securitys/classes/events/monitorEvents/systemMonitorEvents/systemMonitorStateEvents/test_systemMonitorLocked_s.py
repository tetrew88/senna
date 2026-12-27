"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorStateEvents.systemMonitorLocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemMonitorLocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemMonitorLocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemMonitorLocked
    target = SystemMonitorTarget()
