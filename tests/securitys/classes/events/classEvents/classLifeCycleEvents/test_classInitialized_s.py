"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classLifeCycleEvents.classInitialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_classInitialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ClassInitialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ClassInitialized
    target = MainClassTarget()
