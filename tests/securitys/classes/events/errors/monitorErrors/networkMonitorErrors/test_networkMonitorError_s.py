"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorError import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkMonitorError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkMonitorError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkMonitorError
    target = NetworkMonitorTarget()
