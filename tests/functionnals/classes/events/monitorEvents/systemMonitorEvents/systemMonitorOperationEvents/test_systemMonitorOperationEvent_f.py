"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorOperationEvents.systemMonitorOperationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemMonitorOperationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemMonitorOperationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemMonitorOperationEvent
    target = SystemMonitorTarget()
