"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorMetadataEvents.placeMonitorDescriptionUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeMonitorDescriptionUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceMonitorDescriptionUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceMonitorDescriptionUpdated
    target = PlaceMonitorTarget()