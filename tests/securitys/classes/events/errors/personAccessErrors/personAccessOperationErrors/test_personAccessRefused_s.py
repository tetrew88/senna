"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessOperationErrors.personAccessRefused import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAccessRefused_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAccessRefused

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAccessRefused
    target = PersonAccessTarget()
