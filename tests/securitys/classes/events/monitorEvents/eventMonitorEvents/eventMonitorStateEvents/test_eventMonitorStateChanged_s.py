"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorStateEvents.eventMonitorStateChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventMonitorStateChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventMonitorStateChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventMonitorStateChanged
    target = EventMonitorTarget()
