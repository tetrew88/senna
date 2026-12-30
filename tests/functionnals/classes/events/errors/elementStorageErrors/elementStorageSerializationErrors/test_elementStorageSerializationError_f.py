"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageSerializationErrors.elementStorageSerializationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementStorageSerializationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementStorageSerializationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementStorageSerializationError
    target = ElementStorageTarget()