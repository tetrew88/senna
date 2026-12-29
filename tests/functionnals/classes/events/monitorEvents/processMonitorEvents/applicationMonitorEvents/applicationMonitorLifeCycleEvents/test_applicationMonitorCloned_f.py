"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorLifeCycleEvents.applicationMonitorCloned import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationMonitorCloned_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationMonitorCloned

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationMonitorCloned
    target = ApplicationMonitorTarget()
