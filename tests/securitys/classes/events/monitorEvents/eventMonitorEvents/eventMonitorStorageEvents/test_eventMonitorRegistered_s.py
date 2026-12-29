"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorStorageEvents.eventMonitorRegistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventMonitorRegistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventMonitorRegistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventMonitorRegistered
    target = EventMonitorTarget()
