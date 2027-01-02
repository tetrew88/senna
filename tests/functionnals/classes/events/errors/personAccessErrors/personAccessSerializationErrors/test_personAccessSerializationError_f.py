"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessSerializationErrors.personAccessSerializationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAccessSerializationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAccessSerializationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAccessSerializationError
    target = PersonAccessTarget()
