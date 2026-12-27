"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classTagsErrors.classTagsError import *
from tests.commons.commonTargetEventTests_s import *

class Test_classTagsError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ClassTagsError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ClassTagsError
    target = MainClassTarget()
