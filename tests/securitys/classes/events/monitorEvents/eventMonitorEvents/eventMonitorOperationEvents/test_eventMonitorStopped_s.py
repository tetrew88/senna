"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorOperationEvents.eventMonitorStopped import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventMonitorStopped_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventMonitorStopped

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventMonitorStopped
    target = EventMonitorTarget()
