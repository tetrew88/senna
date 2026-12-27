"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.networkMonitorEvents.networkMonitorMetadataEvents.networkMonitorMetadataEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkMonitorMetadataEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkMonitorMetadataEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkMonitorMetadataEvent
    target = NetworkMonitorTarget()
