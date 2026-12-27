"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classSerializationErrors.classSerializationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_classSerializationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ClassSerializationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ClassSerializationError
    target = MainClassTarget()
