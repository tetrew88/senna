"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorAccessErrors.applicationMonitorAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationMonitorAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationMonitorAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationMonitorAccessError
    target = ApplicationMonitorTarget()
