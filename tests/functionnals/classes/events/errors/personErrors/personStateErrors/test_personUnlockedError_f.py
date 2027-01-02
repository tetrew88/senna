"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personStateErrors.personUnlockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_personUnlockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonUnlockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonUnlockedError
    target = PersonTarget()
