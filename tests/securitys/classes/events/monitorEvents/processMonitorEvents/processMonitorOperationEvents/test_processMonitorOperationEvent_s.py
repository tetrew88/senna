"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorOperationEvents.processMonitorOperationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_processMonitorOperationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessMonitorOperationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessMonitorOperationEvent
    target = ProcessMonitorTarget()
