"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorMetadataEvents.placeMonitorIdentityUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeMonitorIdentityUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceMonitorIdentityUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceMonitorIdentityUpdated
    target = PlaceMonitorTarget()