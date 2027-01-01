"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorMetadataEvents.measureMonitorMetadataEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureMonitorMetadataEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureMonitorMetadataEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureMonitorMetadataEvent
    target = MeasureMonitorTarget()