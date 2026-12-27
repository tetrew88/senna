"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorOperationErrors.failedCheckHosts import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckHosts_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckHosts

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckHosts
    target = NetworkMonitorTarget()
