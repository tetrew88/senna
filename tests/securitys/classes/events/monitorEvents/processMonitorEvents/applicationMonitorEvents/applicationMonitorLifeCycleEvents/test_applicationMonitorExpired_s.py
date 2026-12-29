"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorLifeCycleEvents.applicationMonitorExpired import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationMonitorExpired_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationMonitorExpired

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationMonitorExpired
    target = ApplicationMonitorTarget()
