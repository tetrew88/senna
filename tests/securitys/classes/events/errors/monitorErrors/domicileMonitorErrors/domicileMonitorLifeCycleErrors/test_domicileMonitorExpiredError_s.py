"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorLifeCycleErrors.domicileMonitorExpiredError import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileMonitorExpiredError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileMonitorExpiredError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileMonitorExpiredError
    target = DomicileMonitorTarget()