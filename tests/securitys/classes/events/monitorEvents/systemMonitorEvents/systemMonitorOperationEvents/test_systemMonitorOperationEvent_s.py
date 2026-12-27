"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorOperationEvents.systemMonitorOperationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemMonitorOperationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemMonitorOperationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemMonitorOperationEvent
    target = SystemMonitorTarget()
