"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorAccessEvents.applicationMonitorInspected import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationMonitorInspected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationMonitorInspected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationMonitorInspected
    target = ApplicationMonitorTarget()
