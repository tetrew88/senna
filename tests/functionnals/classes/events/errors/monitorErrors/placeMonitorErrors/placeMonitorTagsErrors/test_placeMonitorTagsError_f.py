"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorTagsErrors.placeMonitorTagsError import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeMonitorTagsError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceMonitorTagsError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceMonitorTagsError
    target = PlaceMonitorTarget()