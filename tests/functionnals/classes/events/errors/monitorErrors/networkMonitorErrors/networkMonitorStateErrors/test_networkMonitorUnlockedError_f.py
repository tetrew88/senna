"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorStateErrors.networkMonitorUnlockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkMonitorUnlockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkMonitorUnlockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkMonitorUnlockedError
    target = NetworkMonitorTarget()
