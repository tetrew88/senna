"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageOperationErrors.elementStorageOperationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementStorageOperationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementStorageOperationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementStorageOperationError
    target = ElementStorageTarget()