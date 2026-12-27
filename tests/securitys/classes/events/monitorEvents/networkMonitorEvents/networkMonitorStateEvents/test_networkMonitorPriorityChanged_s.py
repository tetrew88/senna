"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorStateEvents.networkMonitorPriorityChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkMonitorPriorityChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkMonitorPriorityChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkMonitorPriorityChanged
    target = NetworkMonitorTarget()
