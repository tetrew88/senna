"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessStateErrors.personAccessStateError import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAccessStateError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAccessStateError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAccessStateError
    target = PersonAccessTarget()
