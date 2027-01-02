"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessOperationErrors.personAccessAlreadyExists import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAccessAlreadyExists_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAccessAlreadyExists

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAccessAlreadyExists
    target = PersonAccessTarget()
