"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorOperationEvents.networkMonitorStarted import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkMonitorStarted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkMonitorStarted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkMonitorStarted
    target = NetworkMonitorTarget()
