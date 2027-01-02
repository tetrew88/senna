"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personAccessErrors.personAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAccessError
    target = PersonTarget()
