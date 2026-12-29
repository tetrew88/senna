"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorLifeCycleEvents.eventMonitorTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventMonitorTimeToLiveResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventMonitorTimeToLiveResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventMonitorTimeToLiveResetted
    target = EventMonitorTarget()
