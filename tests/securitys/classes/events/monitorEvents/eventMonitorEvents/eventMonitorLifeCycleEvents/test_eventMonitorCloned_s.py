"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorLifeCycleEvents.eventMonitorCloned import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventMonitorCloned_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventMonitorCloned

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventMonitorCloned
    target = EventMonitorTarget()
