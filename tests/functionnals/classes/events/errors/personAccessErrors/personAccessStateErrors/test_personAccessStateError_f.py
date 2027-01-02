"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessStateErrors.personAccessStateError import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAccessStateError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAccessStateError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAccessStateError
    target = PersonAccessTarget()
