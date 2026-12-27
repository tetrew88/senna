"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classLifeCycleEvents.classCloned import *
from tests.commons.commonTargetEventTests_s import *

class Test_classCloned_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ClassCloned

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ClassCloned
    target = MainClassTarget()
