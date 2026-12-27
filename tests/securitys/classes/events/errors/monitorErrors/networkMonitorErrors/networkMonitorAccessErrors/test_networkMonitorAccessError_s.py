"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorAccessErrors.networkMonitorAccessError import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkMonitorAccessError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkMonitorAccessError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkMonitorAccessError
    target = NetworkMonitorTarget()
