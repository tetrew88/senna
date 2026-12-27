"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorMetadataEvents.networkMonitorMetadataEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkMonitorMetadataEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkMonitorMetadataEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkMonitorMetadataEvent
    target = NetworkMonitorTarget()
