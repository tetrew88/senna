"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureMonitorNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureMonitorNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureMonitorNotConform
    target = MeasureMonitorTarget()