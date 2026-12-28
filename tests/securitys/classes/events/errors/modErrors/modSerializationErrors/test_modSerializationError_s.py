"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modSerializationErrors.modSerializationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_modSerializationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModSerializationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModSerializationError
    target = ModTarget()
