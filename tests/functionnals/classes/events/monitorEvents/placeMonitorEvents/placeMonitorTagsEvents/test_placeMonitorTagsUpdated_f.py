"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorTagsEvents.placeMonitorTagsUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeMonitorTagsUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceMonitorTagsUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceMonitorTagsUpdated
    target = PlaceMonitorTarget()