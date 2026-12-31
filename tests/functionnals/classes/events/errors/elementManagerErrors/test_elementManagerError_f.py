"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerError import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementManagerError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementManagerError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementManagerError
    target = ElementManagerTarget()