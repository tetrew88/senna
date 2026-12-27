"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorStateErrors.monitorInactiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_monitorInactiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MonitorInactiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MonitorInactiveError
    target = MonitorTarget()
