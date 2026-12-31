"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerAccessErrors.elementManagerAccessDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementManagerAccessDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementManagerAccessDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementManagerAccessDenied
    target = ElementManagerTarget()