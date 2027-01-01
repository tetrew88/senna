"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureMonitorAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureMonitorAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureMonitorAttributeNotConform
    target = MeasureMonitorTarget()