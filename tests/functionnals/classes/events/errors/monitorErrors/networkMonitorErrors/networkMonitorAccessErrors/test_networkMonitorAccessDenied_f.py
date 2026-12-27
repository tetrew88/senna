"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorAccessErrors.networkMonitorAccessDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkMonitorAccessDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkMonitorAccessDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkMonitorAccessDenied
    target = NetworkMonitorTarget()
