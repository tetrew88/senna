"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorLifeCycleEvents.eventMonitorUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventMonitorUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventMonitorUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventMonitorUpdated
    target = EventMonitorTarget()
