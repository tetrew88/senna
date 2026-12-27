"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classTagsEvents.classTagsUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_classTagsUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ClassTagsUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ClassTagsUpdated
    target = MainClassTarget()
