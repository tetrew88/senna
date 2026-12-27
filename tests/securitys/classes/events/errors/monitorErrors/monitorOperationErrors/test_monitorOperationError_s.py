"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorOperationErrors.monitorOperationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_monitorOperationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MonitorOperationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MonitorOperationError
    target = MonitorTarget()
