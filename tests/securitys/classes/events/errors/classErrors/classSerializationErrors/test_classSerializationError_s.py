"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classSerializationErrors.classSerializationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_classSerializationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ClassSerializationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ClassSerializationError
    target = MainClassTarget()
