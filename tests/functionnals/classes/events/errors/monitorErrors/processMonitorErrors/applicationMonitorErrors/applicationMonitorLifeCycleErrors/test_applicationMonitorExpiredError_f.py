"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorLifeCycleErrors.applicationMonitorExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationMonitorExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationMonitorExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationMonitorExpiredError
    target = ApplicationMonitorTarget()
