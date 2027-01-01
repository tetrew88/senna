"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorTagsErrors.measureMonitorTagsError import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureMonitorTagsError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureMonitorTagsError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureMonitorTagsError
    target = MeasureMonitorTarget()