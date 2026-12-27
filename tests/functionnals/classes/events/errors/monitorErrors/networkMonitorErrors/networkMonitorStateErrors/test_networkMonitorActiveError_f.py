"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorStateErrors.networkMonitorActiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkMonitorActiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkMonitorActiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkMonitorActiveError
    target = NetworkMonitorTarget()
