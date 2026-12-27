"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_toolNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ToolNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ToolNotConform
    target = ToolTarget()
