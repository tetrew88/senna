"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorStateErrors.domicileMonitorUnlockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileMonitorUnlockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileMonitorUnlockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileMonitorUnlockedError
    target = DomicileMonitorTarget()