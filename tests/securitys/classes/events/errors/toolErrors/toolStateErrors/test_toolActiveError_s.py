"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolStateErrors.toolActiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_toolActiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ToolActiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ToolActiveError
    target = ToolTarget()
