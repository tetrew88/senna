"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorLifeCycleErrors.networkMonitorLifeCycleError import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkMonitorLifeCycleError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkMonitorLifeCycleError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkMonitorLifeCycleError
    target = NetworkMonitorTarget()
