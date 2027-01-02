"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessStateErrors.personAccessPriorityError import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAccessPriorityError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAccessPriorityError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAccessPriorityError
    target = PersonAccessTarget()
