"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolAccessErrors.toolAccessDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_toolAccessDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ToolAccessDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ToolAccessDenied
    target = ToolTarget()
