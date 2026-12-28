"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.applicationToolErrors.applicationToolError import *
from classes.tools.applicationTools.applicationTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationToolError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationToolError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationToolError
    target = ToolTarget(ApplicationTool)
