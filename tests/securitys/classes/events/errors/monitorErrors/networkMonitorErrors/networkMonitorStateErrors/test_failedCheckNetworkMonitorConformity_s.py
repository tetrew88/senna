"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorStateErrors.failedCheckNetworkMonitorConformity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckNetworkMonitorConformity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckNetworkMonitorConformity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckNetworkMonitorConformity
    target = NetworkMonitorTarget()
