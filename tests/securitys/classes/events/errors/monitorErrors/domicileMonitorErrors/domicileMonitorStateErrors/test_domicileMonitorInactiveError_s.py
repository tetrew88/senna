"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorStateErrors.domicileMonitorInactiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileMonitorInactiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileMonitorInactiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileMonitorInactiveError
    target = DomicileMonitorTarget()