"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classLifeCycleEvents.classExpired import *
from tests.commons.commonTargetEventTests_s import *

class Test_classExpired_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ClassExpired

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ClassExpired
    target = MainClassTarget()
