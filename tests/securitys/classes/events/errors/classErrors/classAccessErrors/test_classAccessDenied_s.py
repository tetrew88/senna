"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classAccessErrors.classAccessDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_classAccessDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ClassAccessDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ClassAccessDenied
    target = MainClassTarget()
