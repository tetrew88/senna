"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classTagsEvents.classTagAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_classTagAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ClassTagAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ClassTagAdded
    target = MainClassTarget()
