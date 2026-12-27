"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorAccessErrors.networkMonitorAccessDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkMonitorAccessDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkMonitorAccessDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkMonitorAccessDenied
    target = NetworkMonitorTarget()
