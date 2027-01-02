"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessStateErrors.personAccessLockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAccessLockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAccessLockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAccessLockedError
    target = PersonAccessTarget()
