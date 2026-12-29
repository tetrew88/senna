"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorOperationErrors.applicationMonitorOperationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationMonitorOperationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationMonitorOperationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationMonitorOperationError
    target = ApplicationMonitorTarget()
