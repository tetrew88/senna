"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorStateErrors.domicileMonitorReadOnlyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileMonitorReadOnlyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileMonitorReadOnlyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileMonitorReadOnlyError
    target = DomicileMonitorTarget()