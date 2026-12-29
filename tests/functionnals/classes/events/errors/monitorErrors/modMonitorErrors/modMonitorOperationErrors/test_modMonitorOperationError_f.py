"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorOperationErrors.modMonitorOperationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_modMonitorOperationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModMonitorOperationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModMonitorOperationError
    target = ModMonitorTarget()
