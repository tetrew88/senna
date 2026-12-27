"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_toolNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ToolNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ToolNotConform
    target = ToolTarget()
