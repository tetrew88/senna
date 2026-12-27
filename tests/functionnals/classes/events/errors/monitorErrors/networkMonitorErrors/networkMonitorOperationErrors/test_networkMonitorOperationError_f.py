"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorOperationErrors.networkMonitorOperationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkMonitorOperationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkMonitorOperationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkMonitorOperationError
    target = NetworkMonitorTarget()
