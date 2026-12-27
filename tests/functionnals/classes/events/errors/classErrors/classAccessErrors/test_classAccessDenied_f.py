"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classAccessErrors.classAccessDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_classAccessDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ClassAccessDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ClassAccessDenied
    target = MainClassTarget()
