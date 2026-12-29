"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorError import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationMonitorError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationMonitorError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationMonitorError
    target = ApplicationMonitorTarget()
