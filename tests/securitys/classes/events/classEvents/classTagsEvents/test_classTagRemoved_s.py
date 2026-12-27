"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classTagsEvents.classTagRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_classTagRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ClassTagRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ClassTagRemoved
    target = MainClassTarget()
