"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStorageErrors.operatingSystemStorageError import *
from tests.commons.commonTargetEventTests_s import *

class Test_operatingSystemStorageError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the OperatingSystemStorageError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = OperatingSystemStorageError
    target = OperatingSystemTarget()
