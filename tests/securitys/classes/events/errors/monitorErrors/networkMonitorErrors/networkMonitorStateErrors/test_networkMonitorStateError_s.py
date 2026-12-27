"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorStateErrors.networkMonitorStateError import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkMonitorStateError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkMonitorStateError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkMonitorStateError
    target = NetworkMonitorTarget()
