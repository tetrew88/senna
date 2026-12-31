"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorMetadataEvents.placeMonitorExtraDataUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeMonitorExtraDataUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceMonitorExtraDataUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceMonitorExtraDataUpdated
    target = PlaceMonitorTarget()