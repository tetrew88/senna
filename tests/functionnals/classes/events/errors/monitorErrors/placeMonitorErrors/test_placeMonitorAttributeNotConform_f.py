"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeMonitorAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceMonitorAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceMonitorAttributeNotConform
    target = PlaceMonitorTarget()