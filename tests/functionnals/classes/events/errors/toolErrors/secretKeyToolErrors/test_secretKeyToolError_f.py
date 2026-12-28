"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.secretKeyToolErrors.secretKeyToolError import *
from classes.tools.secretKeyTools.secretKeyTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyToolError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyToolError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyToolError
    target = ToolTarget(SecretKeyTool)
