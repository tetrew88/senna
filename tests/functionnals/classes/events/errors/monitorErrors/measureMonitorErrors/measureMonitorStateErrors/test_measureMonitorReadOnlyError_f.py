"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorStateErrors.measureMonitorReadOnlyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_measureMonitorReadOnlyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MeasureMonitorReadOnlyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MeasureMonitorReadOnlyError
    target = MeasureMonitorTarget()