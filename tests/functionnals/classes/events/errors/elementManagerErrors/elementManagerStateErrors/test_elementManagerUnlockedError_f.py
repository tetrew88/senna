"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerStateErrors.elementManagerUnlockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementManagerUnlockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementManagerUnlockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementManagerUnlockedError
    target = ElementManagerTarget()