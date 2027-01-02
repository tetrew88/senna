"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessStateErrors.personAccessInactiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAccessInactiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAccessInactiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAccessInactiveError
    target = PersonAccessTarget()
