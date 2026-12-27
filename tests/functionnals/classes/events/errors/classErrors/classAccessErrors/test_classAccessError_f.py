"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classAccessErrors.classAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_classAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ClassAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ClassAccessError
    target = MainClassTarget()
