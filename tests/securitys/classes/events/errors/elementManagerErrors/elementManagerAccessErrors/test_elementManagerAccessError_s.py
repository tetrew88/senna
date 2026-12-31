"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerAccessErrors.elementManagerAccessError import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementManagerAccessError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementManagerAccessError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementManagerAccessError
    target = ElementManagerTarget()