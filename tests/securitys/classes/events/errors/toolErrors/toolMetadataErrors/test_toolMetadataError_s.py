"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolMetadataErrors.toolMetadataError import *
from tests.commons.commonTargetEventTests_s import *

class Test_toolMetadataError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ToolMetadataError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ToolMetadataError
    target = ToolTarget()
