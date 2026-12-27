"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorLifeCycleEvents.networkMonitorCreated import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkMonitorCreated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkMonitorCreated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkMonitorCreated
    target = NetworkMonitorTarget()
