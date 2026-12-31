"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorMetadataEvents.placeMonitorDescriptionUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeMonitorDescriptionUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceMonitorDescriptionUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceMonitorDescriptionUpdated
    target = PlaceMonitorTarget()