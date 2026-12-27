"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorStateErrors.networkMonitorPriorityError import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkMonitorPriorityError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkMonitorPriorityError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkMonitorPriorityError
    target = NetworkMonitorTarget()
