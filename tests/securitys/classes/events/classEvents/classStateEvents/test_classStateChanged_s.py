"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classStateEvents.classStateChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_classStateChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ClassStateChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ClassStateChanged
    target = MainClassTarget()
