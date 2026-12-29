"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorStorageEvents.eventMonitorUnregistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventMonitorUnregistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventMonitorUnregistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventMonitorUnregistered
    target = EventMonitorTarget()
