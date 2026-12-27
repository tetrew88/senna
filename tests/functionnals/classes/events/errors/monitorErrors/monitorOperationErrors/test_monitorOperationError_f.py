"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorOperationErrors.monitorOperationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_monitorOperationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MonitorOperationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MonitorOperationError
    target = MonitorTarget()
