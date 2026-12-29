"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorStorageEvents.eventMonitorStorageEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventMonitorStorageEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventMonitorStorageEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventMonitorStorageEvent
    target = EventMonitorTarget()
