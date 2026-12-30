"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorStateErrors.domicileMonitorActiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileMonitorActiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileMonitorActiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileMonitorActiveError
    target = DomicileMonitorTarget()