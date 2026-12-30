"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorStateErrors.domicileMonitorLockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileMonitorLockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileMonitorLockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileMonitorLockedError
    target = DomicileMonitorTarget()