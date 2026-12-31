"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorMetadataEvents.placeMonitorExtraDataUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeMonitorExtraDataUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceMonitorExtraDataUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceMonitorExtraDataUpdated
    target = PlaceMonitorTarget()