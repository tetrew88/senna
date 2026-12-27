"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classLifeCycleEvents.classCloned import *
from tests.commons.commonTargetEventTests_f import *

class Test_classCloned_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ClassCloned

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ClassCloned
    target = MainClassTarget()
