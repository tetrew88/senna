"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_toolAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ToolAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ToolAttributeNotConform
    target = ToolTarget()
