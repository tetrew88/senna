"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessStateErrors.personAccessPriorityError import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAccessPriorityError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAccessPriorityError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAccessPriorityError
    target = PersonAccessTarget()
