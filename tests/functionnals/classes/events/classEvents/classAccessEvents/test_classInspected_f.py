"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classAccessEvents.classInspected import *
from tests.commons.commonTargetEventTests_f import *

class Test_classInspected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ClassInspected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ClassInspected
    target = MainClassTarget()
