"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorLifeCycleErrors.networkMonitorExpiredError import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkMonitorExpiredError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkMonitorExpiredError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkMonitorExpiredError
    target = NetworkMonitorTarget()
