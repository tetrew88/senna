"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorStateErrors.domicileMonitorActiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileMonitorActiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileMonitorActiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileMonitorActiveError
    target = DomicileMonitorTarget()