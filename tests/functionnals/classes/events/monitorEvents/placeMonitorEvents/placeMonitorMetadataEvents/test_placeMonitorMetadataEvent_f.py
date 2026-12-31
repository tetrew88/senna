"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorMetadataEvents.placeMonitorMetadataEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeMonitorMetadataEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceMonitorMetadataEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceMonitorMetadataEvent
    target = PlaceMonitorTarget()