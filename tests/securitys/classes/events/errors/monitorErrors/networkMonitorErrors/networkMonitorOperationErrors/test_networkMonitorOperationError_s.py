"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorOperationErrors.networkMonitorOperationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkMonitorOperationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkMonitorOperationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkMonitorOperationError
    target = NetworkMonitorTarget()
