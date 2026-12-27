"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorStateErrors.networkMonitorLockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkMonitorLockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkMonitorLockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkMonitorLockedError
    target = NetworkMonitorTarget()
