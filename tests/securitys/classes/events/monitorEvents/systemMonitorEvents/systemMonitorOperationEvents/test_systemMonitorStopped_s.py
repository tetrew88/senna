"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorOperationEvents.systemMonitorStopped import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemMonitorStopped_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemMonitorStopped

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemMonitorStopped
    target = SystemMonitorTarget()
