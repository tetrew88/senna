"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessOperationErrors.personAccessOperationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAccessOperationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAccessOperationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAccessOperationError
    target = PersonAccessTarget()
