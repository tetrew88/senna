"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.applicationToolErrors.applicationToolError import *
from classes.tools.applicationTools.applicationTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationToolError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationToolError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationToolError
    target = ToolTarget(ApplicationTool)
