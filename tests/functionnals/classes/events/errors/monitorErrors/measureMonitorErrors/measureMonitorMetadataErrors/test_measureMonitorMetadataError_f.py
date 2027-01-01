"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorMetadataErrors.measureMonitorMetadataError import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureMonitorMetadataError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureMonitorMetadataError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureMonitorMetadataError
    target = MeasureMonitorTarget()