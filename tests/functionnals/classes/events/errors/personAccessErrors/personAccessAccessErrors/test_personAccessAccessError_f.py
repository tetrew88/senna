"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessAccessErrors.personAccessAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAccessAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAccessAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAccessAccessError
    target = PersonAccessTarget()
