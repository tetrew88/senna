"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageSerializationErrors.elementStorageSerializationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementStorageSerializationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementStorageSerializationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementStorageSerializationError
    target = ElementStorageTarget()