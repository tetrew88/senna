"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorStateEvents.eventMonitorPriorityChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventMonitorPriorityChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventMonitorPriorityChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventMonitorPriorityChanged
    target = EventMonitorTarget()
