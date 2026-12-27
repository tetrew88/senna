"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorStateErrors.failedCheckNetworkMonitorConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckNetworkMonitorConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckNetworkMonitorConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckNetworkMonitorConformity
    target = NetworkMonitorTarget()
