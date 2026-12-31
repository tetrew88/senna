"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorMetadataEvents.placeMonitorMetadataEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeMonitorMetadataEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceMonitorMetadataEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceMonitorMetadataEvent
    target = PlaceMonitorTarget()