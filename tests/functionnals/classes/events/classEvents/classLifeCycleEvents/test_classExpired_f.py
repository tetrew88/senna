"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classLifeCycleEvents.classExpired import *
from tests.commons.commonTargetEventTests_f import *

class Test_classExpired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ClassExpired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ClassExpired
    target = MainClassTarget()
