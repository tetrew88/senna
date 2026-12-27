"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorStateErrors.networkMonitorUnlockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkMonitorUnlockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkMonitorUnlockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkMonitorUnlockedError
    target = NetworkMonitorTarget()
