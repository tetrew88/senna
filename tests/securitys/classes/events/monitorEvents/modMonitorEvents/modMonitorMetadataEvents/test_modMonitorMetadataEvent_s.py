"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorMetadataEvents.modMonitorMetadataEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_modMonitorMetadataEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModMonitorMetadataEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModMonitorMetadataEvent
    target = ModMonitorTarget()
