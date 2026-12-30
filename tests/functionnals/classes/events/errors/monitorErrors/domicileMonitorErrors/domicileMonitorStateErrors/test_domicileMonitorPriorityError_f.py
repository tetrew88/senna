"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorStateErrors.domicileMonitorPriorityError import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileMonitorPriorityError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileMonitorPriorityError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileMonitorPriorityError
    target = DomicileMonitorTarget()