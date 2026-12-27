"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorStateEvents.networkMonitorConformityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkMonitorConformityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkMonitorConformityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkMonitorConformityChecked
    target = NetworkMonitorTarget()
