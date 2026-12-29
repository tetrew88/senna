"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorLifeCycleEvents.eventMonitorInitialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventMonitorInitialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventMonitorInitialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventMonitorInitialized
    target = EventMonitorTarget()
