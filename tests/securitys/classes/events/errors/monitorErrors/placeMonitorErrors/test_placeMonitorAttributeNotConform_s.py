"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorAttributeNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeMonitorAttributeNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceMonitorAttributeNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceMonitorAttributeNotConform
    target = PlaceMonitorTarget()