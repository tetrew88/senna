"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorLifeCycleEvents.applicationMonitorLifeCycleEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationMonitorLifeCycleEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationMonitorLifeCycleEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationMonitorLifeCycleEvent
    target = ApplicationMonitorTarget()
