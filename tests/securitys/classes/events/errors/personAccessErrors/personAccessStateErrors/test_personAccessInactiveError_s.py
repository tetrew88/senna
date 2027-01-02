"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessStateErrors.personAccessInactiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAccessInactiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAccessInactiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAccessInactiveError
    target = PersonAccessTarget()
