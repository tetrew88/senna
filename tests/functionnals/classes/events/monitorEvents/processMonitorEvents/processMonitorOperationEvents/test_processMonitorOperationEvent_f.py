"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorOperationEvents.processMonitorOperationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_processMonitorOperationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessMonitorOperationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessMonitorOperationEvent
    target = ProcessMonitorTarget()
