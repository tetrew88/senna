"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorLifeCycleEvents.networkMonitorUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkMonitorUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkMonitorUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkMonitorUpdated
    target = NetworkMonitorTarget()
