"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemSerializationErrors.systemSerializationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemSerializationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemSerializationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemSerializationError
    target = SystemTarget()
