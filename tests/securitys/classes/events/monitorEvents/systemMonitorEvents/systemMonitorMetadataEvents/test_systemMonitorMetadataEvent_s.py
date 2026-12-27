"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorMetadataEvents.systemMonitorMetadataEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemMonitorMetadataEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemMonitorMetadataEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemMonitorMetadataEvent
    target = SystemMonitorTarget()
