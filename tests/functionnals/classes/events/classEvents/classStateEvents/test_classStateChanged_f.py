"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classStateEvents.classStateChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_classStateChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ClassStateChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ClassStateChanged
    target = MainClassTarget()
