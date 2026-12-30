"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorLifeCycleErrors.domicileMonitorLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileMonitorLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileMonitorLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileMonitorLifeCycleError
    target = DomicileMonitorTarget()