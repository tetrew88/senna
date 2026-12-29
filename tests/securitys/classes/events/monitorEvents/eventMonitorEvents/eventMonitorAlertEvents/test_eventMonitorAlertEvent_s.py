"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorAlertEvents.eventMonitorAlertEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventMonitorAlertEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventMonitorAlertEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventMonitorAlertEvent
    target = EventMonitorTarget()
