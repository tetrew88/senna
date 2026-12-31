"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerSerializationErrors.elementManagerSerializationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementManagerSerializationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementManagerSerializationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementManagerSerializationError
    target = ElementManagerTarget()