"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorStateEvents.systemMonitorPriorityChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemMonitorPriorityChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemMonitorPriorityChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemMonitorPriorityChanged
    target = SystemMonitorTarget()
