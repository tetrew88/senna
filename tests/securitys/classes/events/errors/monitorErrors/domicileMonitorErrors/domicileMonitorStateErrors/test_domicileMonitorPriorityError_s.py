"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorStateErrors.domicileMonitorPriorityError import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileMonitorPriorityError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileMonitorPriorityError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileMonitorPriorityError
    target = DomicileMonitorTarget()