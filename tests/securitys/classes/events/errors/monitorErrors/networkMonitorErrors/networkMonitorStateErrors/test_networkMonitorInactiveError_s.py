"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorStateErrors.networkMonitorInactiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkMonitorInactiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkMonitorInactiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkMonitorInactiveError
    target = NetworkMonitorTarget()
