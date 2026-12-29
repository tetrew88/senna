"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorAccessEvents.eventMonitorInspected import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventMonitorInspected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventMonitorInspected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventMonitorInspected
    target = EventMonitorTarget()
