"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureMonitorNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureMonitorNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureMonitorNotConform
    target = MeasureMonitorTarget()