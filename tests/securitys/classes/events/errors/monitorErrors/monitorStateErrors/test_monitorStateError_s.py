"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorStateErrors.monitorStateError import *
from tests.commons.commonTargetEventTests_s import *

class Test_monitorStateError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MonitorStateError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MonitorStateError
    target = MonitorTarget()
