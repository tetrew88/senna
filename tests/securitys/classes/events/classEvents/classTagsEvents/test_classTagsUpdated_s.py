"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classTagsEvents.classTagsUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_classTagsUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ClassTagsUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ClassTagsUpdated
    target = MainClassTarget()
