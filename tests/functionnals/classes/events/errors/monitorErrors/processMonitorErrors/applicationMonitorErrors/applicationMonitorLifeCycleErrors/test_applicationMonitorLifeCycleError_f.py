"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorLifeCycleErrors.applicationMonitorLifeCycleError import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationMonitorLifeCycleError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationMonitorLifeCycleError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationMonitorLifeCycleError
    target = ApplicationMonitorTarget()
