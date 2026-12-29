"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorStorageEvents.eventMonitorStorageEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventMonitorStorageEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventMonitorStorageEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventMonitorStorageEvent
    target = EventMonitorTarget()
