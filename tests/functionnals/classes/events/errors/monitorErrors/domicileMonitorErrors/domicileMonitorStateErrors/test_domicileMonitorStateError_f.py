"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorStateErrors.domicileMonitorStateError import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileMonitorStateError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileMonitorStateError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileMonitorStateError
    target = DomicileMonitorTarget()