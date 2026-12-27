"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorStateErrors.networkMonitorInactiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkMonitorInactiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkMonitorInactiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkMonitorInactiveError
    target = NetworkMonitorTarget()
