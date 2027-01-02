"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessSerializationErrors.personAccessSerializationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAccessSerializationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAccessSerializationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAccessSerializationError
    target = PersonAccessTarget()
