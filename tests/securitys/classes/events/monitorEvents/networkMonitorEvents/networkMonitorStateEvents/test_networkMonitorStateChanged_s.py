"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorStateEvents.networkMonitorStateChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkMonitorStateChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkMonitorStateChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkMonitorStateChanged
    target = NetworkMonitorTarget()
