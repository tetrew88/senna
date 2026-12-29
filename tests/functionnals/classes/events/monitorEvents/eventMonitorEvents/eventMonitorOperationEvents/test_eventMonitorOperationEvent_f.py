"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorOperationEvents.eventMonitorOperationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventMonitorOperationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventMonitorOperationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventMonitorOperationEvent
    target = EventMonitorTarget()
