"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorAccessEvents.systemMonitorInspected import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemMonitorInspected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemMonitorInspected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemMonitorInspected
    target = SystemMonitorTarget()
