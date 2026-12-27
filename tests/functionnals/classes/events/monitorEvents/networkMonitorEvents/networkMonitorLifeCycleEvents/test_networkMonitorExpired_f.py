"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorLifeCycleEvents.networkMonitorExpired import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkMonitorExpired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkMonitorExpired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkMonitorExpired
    target = NetworkMonitorTarget()
