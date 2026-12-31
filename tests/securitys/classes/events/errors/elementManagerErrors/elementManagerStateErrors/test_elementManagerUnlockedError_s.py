"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerStateErrors.elementManagerUnlockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementManagerUnlockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementManagerUnlockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementManagerUnlockedError
    target = ElementManagerTarget()