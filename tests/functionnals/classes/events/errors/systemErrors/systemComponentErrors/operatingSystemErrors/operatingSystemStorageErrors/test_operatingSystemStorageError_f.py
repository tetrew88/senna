"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStorageErrors.operatingSystemStorageError import *
from tests.commons.commonTargetEventTests_f import *

class Test_operatingSystemStorageError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the OperatingSystemStorageError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = OperatingSystemStorageError
    target = OperatingSystemTarget()
