"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerError import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementManagerError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementManagerError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementManagerError
    target = ElementManagerTarget()