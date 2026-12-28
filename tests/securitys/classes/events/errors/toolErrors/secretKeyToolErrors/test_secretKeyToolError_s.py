"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.secretKeyToolErrors.secretKeyToolError import *
from classes.tools.secretKeyTools.secretKeyTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyToolError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyToolError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyToolError
    target = ToolTarget(SecretKeyTool)
