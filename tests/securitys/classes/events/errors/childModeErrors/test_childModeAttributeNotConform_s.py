"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeAttributeNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_childModeAttributeNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ChildModeAttributeNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ChildModeAttributeNotConform
    target = ChildModeTarget()
