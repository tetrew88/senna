"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorLifeCycleErrors.applicationMonitorLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationMonitorLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationMonitorLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationMonitorLifeCycleError
    target = ApplicationMonitorTarget()
