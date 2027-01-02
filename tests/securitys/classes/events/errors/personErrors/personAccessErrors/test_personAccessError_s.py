"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personAccessErrors.personAccessError import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAccessError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAccessError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAccessError
    target = PersonTarget()
