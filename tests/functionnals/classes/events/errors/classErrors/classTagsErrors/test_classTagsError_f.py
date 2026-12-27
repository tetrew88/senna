"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classTagsErrors.classTagsError import *
from tests.commons.commonTargetEventTests_f import *

class Test_classTagsError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ClassTagsError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ClassTagsError
    target = MainClassTarget()
