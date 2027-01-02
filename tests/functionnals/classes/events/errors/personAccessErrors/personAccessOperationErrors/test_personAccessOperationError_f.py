"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessOperationErrors.personAccessOperationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAccessOperationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAccessOperationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAccessOperationError
    target = PersonAccessTarget()
