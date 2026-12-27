"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorStateErrors.networkMonitorActiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkMonitorActiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkMonitorActiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkMonitorActiveError
    target = NetworkMonitorTarget()
