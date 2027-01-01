"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorSerializationErrors.measureMonitorSerializationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_measureMonitorSerializationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MeasureMonitorSerializationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MeasureMonitorSerializationError
    target = MeasureMonitorTarget()