"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorLifeCycleEvents.networkMonitorTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkMonitorTimeToLiveUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkMonitorTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkMonitorTimeToLiveUpdated
    target = NetworkMonitorTarget()
