"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorLifeCycleEvents.applicationMonitorInitialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationMonitorInitialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationMonitorInitialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationMonitorInitialized
    target = ApplicationMonitorTarget()
