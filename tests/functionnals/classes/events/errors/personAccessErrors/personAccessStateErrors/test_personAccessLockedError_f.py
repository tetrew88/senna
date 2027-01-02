"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessStateErrors.personAccessLockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAccessLockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAccessLockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAccessLockedError
    target = PersonAccessTarget()
