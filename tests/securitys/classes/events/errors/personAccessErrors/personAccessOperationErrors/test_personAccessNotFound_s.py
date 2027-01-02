"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessOperationErrors.personAccessNotFound import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAccessNotFound_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAccessNotFound

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAccessNotFound
    target = PersonAccessTarget()
