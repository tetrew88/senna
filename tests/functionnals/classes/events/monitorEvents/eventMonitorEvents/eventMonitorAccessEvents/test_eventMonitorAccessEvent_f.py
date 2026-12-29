"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorAccessEvents.eventMonitorAccessEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventMonitorAccessEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventMonitorAccessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventMonitorAccessEvent
    target = EventMonitorTarget()
