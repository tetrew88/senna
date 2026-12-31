"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorMetadataEvents.placeMonitorIdentityUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeMonitorIdentityUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceMonitorIdentityUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceMonitorIdentityUpdated
    target = PlaceMonitorTarget()