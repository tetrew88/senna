"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorOperationErrors.failedCheckHosts import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckHosts_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckHosts

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckHosts
    target = NetworkMonitorTarget()
