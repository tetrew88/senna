"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessOperationErrors.personAccessNotFound import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAccessNotFound_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAccessNotFound

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAccessNotFound
    target = PersonAccessTarget()
