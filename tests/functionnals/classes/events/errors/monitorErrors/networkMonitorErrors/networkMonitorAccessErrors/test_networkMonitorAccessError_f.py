"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorAccessErrors.networkMonitorAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkMonitorAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkMonitorAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkMonitorAccessError
    target = NetworkMonitorTarget()
