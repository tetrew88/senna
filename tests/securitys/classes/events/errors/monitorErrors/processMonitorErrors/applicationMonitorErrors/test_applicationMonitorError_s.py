"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorError import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationMonitorError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationMonitorError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationMonitorError
    target = ApplicationMonitorTarget()
