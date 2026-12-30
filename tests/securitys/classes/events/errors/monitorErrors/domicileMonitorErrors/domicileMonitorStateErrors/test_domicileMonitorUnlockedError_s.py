"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorStateErrors.domicileMonitorUnlockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileMonitorUnlockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileMonitorUnlockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileMonitorUnlockedError
    target = DomicileMonitorTarget()