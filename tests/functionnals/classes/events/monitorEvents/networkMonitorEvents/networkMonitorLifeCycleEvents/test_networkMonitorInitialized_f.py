"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorLifeCycleEvents.networkMonitorInitialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkMonitorInitialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkMonitorInitialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkMonitorInitialized
    target = NetworkMonitorTarget()
