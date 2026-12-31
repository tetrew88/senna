"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerStateErrors.elementManagerActiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementManagerActiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementManagerActiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementManagerActiveError
    target = ElementManagerTarget()