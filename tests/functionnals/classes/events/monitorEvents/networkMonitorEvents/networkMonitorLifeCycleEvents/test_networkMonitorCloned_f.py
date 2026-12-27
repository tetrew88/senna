"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorLifeCycleEvents.networkMonitorCloned import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkMonitorCloned_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkMonitorCloned

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkMonitorCloned
    target = NetworkMonitorTarget()
