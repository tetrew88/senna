"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorLifeCycleErrors.applicationMonitorExpiredError import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationMonitorExpiredError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationMonitorExpiredError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationMonitorExpiredError
    target = ApplicationMonitorTarget()
