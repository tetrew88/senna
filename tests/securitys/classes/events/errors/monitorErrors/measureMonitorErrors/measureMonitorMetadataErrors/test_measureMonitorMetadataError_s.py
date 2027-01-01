"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorMetadataErrors.measureMonitorMetadataError import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureMonitorMetadataError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureMonitorMetadataError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureMonitorMetadataError
    target = MeasureMonitorTarget()