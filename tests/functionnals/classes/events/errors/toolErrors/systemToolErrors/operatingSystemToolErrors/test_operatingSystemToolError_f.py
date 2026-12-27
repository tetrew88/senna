"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.systemToolErrors.operatingSystemToolErrors.operatingSystemToolError import *
from classes.tools.systemTools.systemComponentTools.operatingSystemTools.operatingSystemTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_operatingSystemToolError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the OperatingSystemToolError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = OperatingSystemToolError
    target = ToolTarget(OperatingSystemTool)
