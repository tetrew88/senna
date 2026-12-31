"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerStateErrors.elementManagerInactiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementManagerInactiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementManagerInactiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementManagerInactiveError
    target = ElementManagerTarget()