"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerTagsErrors.elementManagerTagsError import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementManagerTagsError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementManagerTagsError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementManagerTagsError
    target = ElementManagerTarget()