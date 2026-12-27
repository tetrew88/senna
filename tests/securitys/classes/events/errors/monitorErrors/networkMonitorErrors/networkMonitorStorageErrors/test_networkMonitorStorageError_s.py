"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorStorageErrors.networkMonitorStorageError import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkMonitorStorageError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkMonitorStorageError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkMonitorStorageError
    target = NetworkMonitorTarget()
