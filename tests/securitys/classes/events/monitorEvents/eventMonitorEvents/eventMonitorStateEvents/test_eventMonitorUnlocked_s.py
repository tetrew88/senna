"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorStateEvents.eventMonitorUnlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventMonitorUnlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventMonitorUnlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventMonitorUnlocked
    target = EventMonitorTarget()
