"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorOperationErrors.domicileMonitorOperationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileMonitorOperationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileMonitorOperationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileMonitorOperationError
    target = DomicileMonitorTarget()