"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorSerializationErrors.measureMonitorSerializationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureMonitorSerializationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureMonitorSerializationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureMonitorSerializationError
    target = MeasureMonitorTarget()