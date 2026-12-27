"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classLifeCycleEvents.classDeleted import *
from tests.commons.commonTargetEventTests_s import *

class Test_classDeleted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ClassDeleted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ClassDeleted
    target = MainClassTarget()
