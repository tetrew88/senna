"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorStateErrors.monitorInactiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_monitorInactiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MonitorInactiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MonitorInactiveError
    target = MonitorTarget()
