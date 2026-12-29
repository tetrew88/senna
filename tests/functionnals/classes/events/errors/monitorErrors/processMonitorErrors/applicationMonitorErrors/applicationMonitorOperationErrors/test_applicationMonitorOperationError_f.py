"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorOperationErrors.applicationMonitorOperationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationMonitorOperationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationMonitorOperationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationMonitorOperationError
    target = ApplicationMonitorTarget()
