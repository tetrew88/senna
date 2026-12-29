"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorLifeCycleEvents.applicationMonitorInitialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationMonitorInitialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationMonitorInitialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationMonitorInitialized
    target = ApplicationMonitorTarget()
