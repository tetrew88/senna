"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemStorageErrors.systemStorageError import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemStorageError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemStorageError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemStorageError
    target = SystemTarget()
