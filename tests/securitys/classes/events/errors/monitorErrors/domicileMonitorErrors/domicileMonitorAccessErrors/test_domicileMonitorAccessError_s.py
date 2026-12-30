"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorAccessErrors.domicileMonitorAccessError import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileMonitorAccessError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileMonitorAccessError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileMonitorAccessError
    target = DomicileMonitorTarget()