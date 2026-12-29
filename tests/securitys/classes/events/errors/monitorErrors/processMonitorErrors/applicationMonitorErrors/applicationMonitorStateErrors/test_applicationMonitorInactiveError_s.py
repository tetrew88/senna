"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorStateErrors.applicationMonitorInactiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationMonitorInactiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationMonitorInactiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationMonitorInactiveError
    target = ApplicationMonitorTarget()
