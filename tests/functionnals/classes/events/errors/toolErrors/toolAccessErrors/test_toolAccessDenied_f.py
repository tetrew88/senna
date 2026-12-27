"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolAccessErrors.toolAccessDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_toolAccessDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ToolAccessDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ToolAccessDenied
    target = ToolTarget()
