"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classAccessErrors.classAccessError import *
from tests.commons.commonTargetEventTests_s import *

class Test_classAccessError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ClassAccessError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ClassAccessError
    target = MainClassTarget()
