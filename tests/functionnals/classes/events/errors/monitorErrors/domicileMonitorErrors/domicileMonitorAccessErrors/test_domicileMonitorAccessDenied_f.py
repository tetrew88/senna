"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorAccessErrors.domicileMonitorAccessDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileMonitorAccessDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileMonitorAccessDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileMonitorAccessDenied
    target = DomicileMonitorTarget()