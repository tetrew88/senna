"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorOperationErrors.domicileMonitorOperationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileMonitorOperationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileMonitorOperationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileMonitorOperationError
    target = DomicileMonitorTarget()