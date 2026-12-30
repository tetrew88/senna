"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorStateErrors.domicileMonitorReadOnlyError import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileMonitorReadOnlyError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileMonitorReadOnlyError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileMonitorReadOnlyError
    target = DomicileMonitorTarget()