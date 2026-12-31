"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeMonitorNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceMonitorNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceMonitorNotConform
    target = PlaceMonitorTarget()