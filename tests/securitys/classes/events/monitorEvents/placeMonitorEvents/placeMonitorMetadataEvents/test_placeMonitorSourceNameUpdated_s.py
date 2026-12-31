"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorMetadataEvents.placeMonitorSourceNameUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeMonitorSourceNameUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceMonitorSourceNameUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceMonitorSourceNameUpdated
    target = PlaceMonitorTarget()