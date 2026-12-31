"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerStateErrors.elementManagerStateError import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementManagerStateError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementManagerStateError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementManagerStateError
    target = ElementManagerTarget()