"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorError import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileMonitorError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileMonitorError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileMonitorError
    target = DomicileMonitorTarget()