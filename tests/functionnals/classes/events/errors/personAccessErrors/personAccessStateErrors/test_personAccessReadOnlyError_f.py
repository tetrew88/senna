"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessStateErrors.personAccessReadOnlyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAccessReadOnlyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAccessReadOnlyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAccessReadOnlyError
    target = PersonAccessTarget()
