"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorStateErrors.domicileMonitorStateError import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileMonitorStateError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileMonitorStateError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileMonitorStateError
    target = DomicileMonitorTarget()