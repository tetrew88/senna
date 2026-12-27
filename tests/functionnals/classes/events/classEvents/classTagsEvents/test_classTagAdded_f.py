"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classTagsEvents.classTagAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_classTagAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ClassTagAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ClassTagAdded
    target = MainClassTarget()
