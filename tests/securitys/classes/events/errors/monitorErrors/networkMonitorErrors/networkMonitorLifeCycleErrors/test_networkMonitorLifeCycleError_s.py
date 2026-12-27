"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorLifeCycleErrors.networkMonitorLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkMonitorLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkMonitorLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkMonitorLifeCycleError
    target = NetworkMonitorTarget()
