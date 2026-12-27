"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorStateErrors.networkMonitorPriorityError import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkMonitorPriorityError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkMonitorPriorityError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkMonitorPriorityError
    target = NetworkMonitorTarget()
