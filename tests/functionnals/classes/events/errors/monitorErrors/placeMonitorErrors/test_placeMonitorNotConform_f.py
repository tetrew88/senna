"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeMonitorNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceMonitorNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceMonitorNotConform
    target = PlaceMonitorTarget()