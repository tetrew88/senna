"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorStorageErrors.monitorStorageError import *
from tests.commons.commonTargetEventTests_f import *

class Test_monitorStorageError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MonitorStorageError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MonitorStorageError
    target = MonitorTarget()
