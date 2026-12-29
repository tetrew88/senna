"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorLifeCycleEvents.eventMonitorExpired import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventMonitorExpired_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventMonitorExpired

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventMonitorExpired
    target = EventMonitorTarget()
