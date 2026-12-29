"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorOperationEvents.eventMonitorStarted import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventMonitorStarted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventMonitorStarted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventMonitorStarted
    target = EventMonitorTarget()
