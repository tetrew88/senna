"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorError import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkMonitorError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkMonitorError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkMonitorError
    target = NetworkMonitorTarget()
