"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorAccessErrors.domicileMonitorAccessDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileMonitorAccessDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileMonitorAccessDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileMonitorAccessDenied
    target = DomicileMonitorTarget()