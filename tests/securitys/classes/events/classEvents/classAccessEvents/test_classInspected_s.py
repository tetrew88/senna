"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classAccessEvents.classInspected import *
from tests.commons.commonTargetEventTests_s import *

class Test_classInspected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ClassInspected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ClassInspected
    target = MainClassTarget()
