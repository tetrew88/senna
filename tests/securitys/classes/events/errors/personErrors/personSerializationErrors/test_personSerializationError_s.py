"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personSerializationErrors.personSerializationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_personSerializationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonSerializationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonSerializationError
    target = PersonTarget()
