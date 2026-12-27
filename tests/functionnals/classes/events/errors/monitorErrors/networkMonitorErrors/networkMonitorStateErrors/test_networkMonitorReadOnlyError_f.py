"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorStateErrors.networkMonitorReadOnlyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkMonitorReadOnlyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkMonitorReadOnlyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkMonitorReadOnlyError
    target = NetworkMonitorTarget()
