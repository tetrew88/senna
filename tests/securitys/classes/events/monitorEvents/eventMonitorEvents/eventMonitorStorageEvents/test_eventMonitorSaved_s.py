"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorStorageEvents.eventMonitorSaved import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventMonitorSaved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventMonitorSaved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventMonitorSaved
    target = EventMonitorTarget()
