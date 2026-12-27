"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorStorageErrors.monitorStorageError import *
from tests.commons.commonTargetEventTests_s import *

class Test_monitorStorageError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MonitorStorageError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MonitorStorageError
    target = MonitorTarget()
