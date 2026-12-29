"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorStateEvents.eventMonitorStateEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventMonitorStateEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventMonitorStateEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventMonitorStateEvent
    target = EventMonitorTarget()
