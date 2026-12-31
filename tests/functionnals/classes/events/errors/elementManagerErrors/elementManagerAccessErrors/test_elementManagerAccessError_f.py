"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerAccessErrors.elementManagerAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementManagerAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementManagerAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementManagerAccessError
    target = ElementManagerTarget()