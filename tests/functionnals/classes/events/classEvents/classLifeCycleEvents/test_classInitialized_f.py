"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classLifeCycleEvents.classInitialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_classInitialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ClassInitialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ClassInitialized
    target = MainClassTarget()
