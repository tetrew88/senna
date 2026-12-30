"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorLifeCycleErrors.domicileMonitorExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileMonitorExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileMonitorExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileMonitorExpiredError
    target = DomicileMonitorTarget()