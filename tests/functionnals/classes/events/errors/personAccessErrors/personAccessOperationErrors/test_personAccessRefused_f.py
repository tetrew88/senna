"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessOperationErrors.personAccessRefused import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAccessRefused_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAccessRefused

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAccessRefused
    target = PersonAccessTarget()
