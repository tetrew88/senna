"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentStorageErrors.systemComponentStorageError import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemComponentStorageError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemComponentStorageError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemComponentStorageError
    target = SystemComponentTarget()
