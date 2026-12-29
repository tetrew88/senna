"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorLifeCycleEvents.applicationMonitorLifeCycleEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationMonitorLifeCycleEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationMonitorLifeCycleEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationMonitorLifeCycleEvent
    target = ApplicationMonitorTarget()
