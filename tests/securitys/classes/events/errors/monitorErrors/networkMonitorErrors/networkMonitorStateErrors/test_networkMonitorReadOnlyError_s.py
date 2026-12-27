"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorStateErrors.networkMonitorReadOnlyError import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkMonitorReadOnlyError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkMonitorReadOnlyError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkMonitorReadOnlyError
    target = NetworkMonitorTarget()
