"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorLifeCycleEvents.applicationMonitorCloned import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationMonitorCloned_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationMonitorCloned

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationMonitorCloned
    target = ApplicationMonitorTarget()
