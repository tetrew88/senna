"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classStateEvents.classPriorityChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_classPriorityChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ClassPriorityChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ClassPriorityChanged
    target = MainClassTarget()
