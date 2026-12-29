"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorAlertEvents.eventMonitorAlertEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventMonitorAlertEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventMonitorAlertEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventMonitorAlertEvent
    target = EventMonitorTarget()
