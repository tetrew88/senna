"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorStateErrors.domicileMonitorInactiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileMonitorInactiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileMonitorInactiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileMonitorInactiveError
    target = DomicileMonitorTarget()