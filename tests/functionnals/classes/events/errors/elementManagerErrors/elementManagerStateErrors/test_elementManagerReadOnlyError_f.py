"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerStateErrors.elementManagerReadOnlyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementManagerReadOnlyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementManagerReadOnlyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementManagerReadOnlyError
    target = ElementManagerTarget()