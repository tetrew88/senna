"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorStateErrors.applicationMonitorInactiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationMonitorInactiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationMonitorInactiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationMonitorInactiveError
    target = ApplicationMonitorTarget()
