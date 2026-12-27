"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classStateEvents.classPriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_classPriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ClassPriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ClassPriorityChanged
    target = MainClassTarget()
