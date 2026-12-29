"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorOperationEvents.eventMonitorOperationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventMonitorOperationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventMonitorOperationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventMonitorOperationEvent
    target = EventMonitorTarget()
