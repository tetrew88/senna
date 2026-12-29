"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorLifeCycleEvents.eventMonitorTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventMonitorTimeToLiveResetted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventMonitorTimeToLiveResetted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventMonitorTimeToLiveResetted
    target = EventMonitorTarget()
