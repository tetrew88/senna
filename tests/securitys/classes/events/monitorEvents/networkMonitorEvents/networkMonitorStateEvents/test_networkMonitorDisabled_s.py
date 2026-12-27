"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorStateEvents.networkMonitorDisabled import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkMonitorDisabled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkMonitorDisabled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkMonitorDisabled
    target = NetworkMonitorTarget()
