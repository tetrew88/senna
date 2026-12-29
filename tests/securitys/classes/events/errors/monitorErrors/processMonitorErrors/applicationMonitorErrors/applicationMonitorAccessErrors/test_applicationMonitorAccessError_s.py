"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorAccessErrors.applicationMonitorAccessError import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationMonitorAccessError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationMonitorAccessError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationMonitorAccessError
    target = ApplicationMonitorTarget()
