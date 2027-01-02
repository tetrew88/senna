"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessAccessErrors.personAccessAccessError import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAccessAccessError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAccessAccessError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAccessAccessError
    target = PersonAccessTarget()
