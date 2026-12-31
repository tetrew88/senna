"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerTagsErrors.elementManagerTagsError import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementManagerTagsError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementManagerTagsError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementManagerTagsError
    target = ElementManagerTarget()