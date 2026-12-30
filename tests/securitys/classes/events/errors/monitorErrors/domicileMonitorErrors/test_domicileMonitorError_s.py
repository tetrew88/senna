"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorError import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileMonitorError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileMonitorError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileMonitorError
    target = DomicileMonitorTarget()