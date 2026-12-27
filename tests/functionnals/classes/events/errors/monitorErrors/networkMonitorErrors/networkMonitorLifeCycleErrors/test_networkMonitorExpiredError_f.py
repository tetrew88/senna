"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorLifeCycleErrors.networkMonitorExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkMonitorExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkMonitorExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkMonitorExpiredError
    target = NetworkMonitorTarget()
