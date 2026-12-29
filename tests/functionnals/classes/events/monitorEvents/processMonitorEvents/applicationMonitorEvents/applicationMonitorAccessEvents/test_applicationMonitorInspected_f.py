"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorAccessEvents.applicationMonitorInspected import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationMonitorInspected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationMonitorInspected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationMonitorInspected
    target = ApplicationMonitorTarget()
