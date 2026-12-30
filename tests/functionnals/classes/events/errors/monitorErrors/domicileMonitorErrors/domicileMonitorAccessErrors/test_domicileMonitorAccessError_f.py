"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorAccessErrors.domicileMonitorAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileMonitorAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileMonitorAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileMonitorAccessError
    target = DomicileMonitorTarget()