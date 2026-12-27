"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorStateErrors.networkMonitorLockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkMonitorLockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkMonitorLockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkMonitorLockedError
    target = NetworkMonitorTarget()
