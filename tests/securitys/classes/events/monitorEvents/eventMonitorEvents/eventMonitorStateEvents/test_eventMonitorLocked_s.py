"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorStateEvents.eventMonitorLocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventMonitorLocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventMonitorLocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventMonitorLocked
    target = EventMonitorTarget()
