"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processStorageErrors.processStorageError import *
from tests.commons.commonTargetEventTests_f import *

class Test_processStorageError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessStorageError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessStorageError
    target = ProcessTarget()
