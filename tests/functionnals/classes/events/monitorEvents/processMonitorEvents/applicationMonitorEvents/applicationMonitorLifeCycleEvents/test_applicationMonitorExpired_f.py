"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorLifeCycleEvents.applicationMonitorExpired import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationMonitorExpired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationMonitorExpired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationMonitorExpired
    target = ApplicationMonitorTarget()
