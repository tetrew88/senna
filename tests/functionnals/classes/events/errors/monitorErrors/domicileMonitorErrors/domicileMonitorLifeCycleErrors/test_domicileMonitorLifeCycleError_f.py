"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorLifeCycleErrors.domicileMonitorLifeCycleError import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileMonitorLifeCycleError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileMonitorLifeCycleError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileMonitorLifeCycleError
    target = DomicileMonitorTarget()