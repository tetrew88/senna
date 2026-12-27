"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorError import *
from tests.commons.commonTargetEventTests_s import *

class Test_monitorError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MonitorError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MonitorError
    target = MonitorTarget()
