"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorStateErrors.networkMonitorStateError import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkMonitorStateError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkMonitorStateError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkMonitorStateError
    target = NetworkMonitorTarget()
