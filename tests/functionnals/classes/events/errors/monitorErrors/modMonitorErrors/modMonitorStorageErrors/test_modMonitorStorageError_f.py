"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorStorageErrors.modMonitorStorageError import *
from tests.commons.commonTargetEventTests_f import *

class Test_modMonitorStorageError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModMonitorStorageError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModMonitorStorageError
    target = ModMonitorTarget()
