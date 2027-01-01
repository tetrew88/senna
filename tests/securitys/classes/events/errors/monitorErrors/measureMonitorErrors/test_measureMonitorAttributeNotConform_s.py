"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorAttributeNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureMonitorAttributeNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureMonitorAttributeNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureMonitorAttributeNotConform
    target = MeasureMonitorTarget()