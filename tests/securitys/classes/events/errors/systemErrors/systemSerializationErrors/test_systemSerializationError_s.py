"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemSerializationErrors.systemSerializationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemSerializationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemSerializationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemSerializationError
    target = SystemTarget()
