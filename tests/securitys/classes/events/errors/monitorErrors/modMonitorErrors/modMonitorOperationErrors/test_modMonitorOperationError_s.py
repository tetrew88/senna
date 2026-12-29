"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorOperationErrors.modMonitorOperationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_modMonitorOperationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModMonitorOperationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModMonitorOperationError
    target = ModMonitorTarget()
