"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorError import *
from tests.commons.commonTargetEventTests_f import *

class Test_monitorError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MonitorError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MonitorError
    target = MonitorTarget()
