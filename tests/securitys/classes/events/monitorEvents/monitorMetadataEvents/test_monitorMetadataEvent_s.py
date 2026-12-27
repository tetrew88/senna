"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorMetadataEvents.monitorMetadataEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_monitorMetadataEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MonitorMetadataEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MonitorMetadataEvent
    target = MonitorTarget()
