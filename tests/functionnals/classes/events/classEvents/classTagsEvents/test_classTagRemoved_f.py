"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classTagsEvents.classTagRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_classTagRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ClassTagRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ClassTagRemoved
    target = MainClassTarget()
