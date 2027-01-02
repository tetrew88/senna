"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessStateErrors.personAccessActiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAccessActiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAccessActiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAccessActiveError
    target = PersonAccessTarget()
