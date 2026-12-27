"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorOperationEvents.networkMonitorStopped import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkMonitorStopped_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkMonitorStopped

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkMonitorStopped
    target = NetworkMonitorTarget()
