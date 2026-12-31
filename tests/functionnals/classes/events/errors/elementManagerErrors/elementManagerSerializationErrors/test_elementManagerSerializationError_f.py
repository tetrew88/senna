"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerSerializationErrors.elementManagerSerializationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementManagerSerializationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementManagerSerializationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementManagerSerializationError
    target = ElementManagerTarget()