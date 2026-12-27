"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.systemToolErrors.operatingSystemToolErrors.operatingSystemToolError import *
from classes.tools.systemTools.systemComponentTools.operatingSystemTools.operatingSystemTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_operatingSystemToolError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the OperatingSystemToolError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = OperatingSystemToolError
    target = ToolTarget(OperatingSystemTool)
