"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processStorageErrors.processStorageError import *
from tests.commons.commonTargetEventTests_s import *

class Test_processStorageError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessStorageError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessStorageError
    target = ProcessTarget()
