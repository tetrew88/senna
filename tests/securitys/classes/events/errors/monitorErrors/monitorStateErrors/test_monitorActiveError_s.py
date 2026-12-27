"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorStateErrors.monitorActiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_monitorActiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MonitorActiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MonitorActiveError
    target = MonitorTarget()
