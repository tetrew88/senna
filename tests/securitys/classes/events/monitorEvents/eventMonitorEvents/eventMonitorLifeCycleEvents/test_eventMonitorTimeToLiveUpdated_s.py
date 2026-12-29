"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorLifeCycleEvents.eventMonitorTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventMonitorTimeToLiveUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventMonitorTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventMonitorTimeToLiveUpdated
    target = EventMonitorTarget()
