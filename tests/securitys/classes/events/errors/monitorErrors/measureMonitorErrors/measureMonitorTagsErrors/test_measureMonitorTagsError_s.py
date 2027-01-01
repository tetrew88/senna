"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorTagsErrors.measureMonitorTagsError import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureMonitorTagsError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureMonitorTagsError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureMonitorTagsError
    target = MeasureMonitorTarget()