"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modSerializationErrors.modSerializationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_modSerializationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModSerializationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModSerializationError
    target = ModTarget()
