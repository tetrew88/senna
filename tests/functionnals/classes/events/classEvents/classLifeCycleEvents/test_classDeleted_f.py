"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classLifeCycleEvents.classDeleted import *
from tests.commons.commonTargetEventTests_f import *

class Test_classDeleted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ClassDeleted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ClassDeleted
    target = MainClassTarget()
