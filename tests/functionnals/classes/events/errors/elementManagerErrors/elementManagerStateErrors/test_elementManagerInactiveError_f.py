"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerStateErrors.elementManagerInactiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementManagerInactiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementManagerInactiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementManagerInactiveError
    target = ElementManagerTarget()