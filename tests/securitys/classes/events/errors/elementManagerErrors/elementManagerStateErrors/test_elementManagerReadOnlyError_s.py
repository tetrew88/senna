"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerStateErrors.elementManagerReadOnlyError import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementManagerReadOnlyError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementManagerReadOnlyError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementManagerReadOnlyError
    target = ElementManagerTarget()