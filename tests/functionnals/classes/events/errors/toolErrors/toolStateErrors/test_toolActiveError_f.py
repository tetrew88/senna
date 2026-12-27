"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolStateErrors.toolActiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_toolActiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ToolActiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ToolActiveError
    target = ToolTarget()
