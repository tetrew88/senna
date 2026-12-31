"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerStateErrors.elementManagerStateError import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementManagerStateError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementManagerStateError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementManagerStateError
    target = ElementManagerTarget()