"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_childModeAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ChildModeAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ChildModeAttributeNotConform
    target = ChildModeTarget()
