"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerStateErrors.elementManagerActiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementManagerActiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementManagerActiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementManagerActiveError
    target = ElementManagerTarget()