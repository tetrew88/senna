"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolAccessErrors.toolAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_toolAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ToolAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ToolAccessError
    target = ToolTarget()
