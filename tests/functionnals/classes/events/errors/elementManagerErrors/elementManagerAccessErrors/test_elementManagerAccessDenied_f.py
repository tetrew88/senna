"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerAccessErrors.elementManagerAccessDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementManagerAccessDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementManagerAccessDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementManagerAccessDenied
    target = ElementManagerTarget()