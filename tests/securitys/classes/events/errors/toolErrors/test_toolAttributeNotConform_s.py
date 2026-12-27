"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolAttributeNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_toolAttributeNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ToolAttributeNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ToolAttributeNotConform
    target = ToolTarget()
