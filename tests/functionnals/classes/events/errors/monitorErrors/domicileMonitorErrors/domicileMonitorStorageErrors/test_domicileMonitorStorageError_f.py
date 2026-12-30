"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorStorageErrors.domicileMonitorStorageError import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileMonitorStorageError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileMonitorStorageError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileMonitorStorageError
    target = DomicileMonitorTarget()