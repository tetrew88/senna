"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessStateErrors.personAccessUnlockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAccessUnlockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAccessUnlockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAccessUnlockedError
    target = PersonAccessTarget()
