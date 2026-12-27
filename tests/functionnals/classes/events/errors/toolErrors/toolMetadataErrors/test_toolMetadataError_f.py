"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolMetadataErrors.toolMetadataError import *
from tests.commons.commonTargetEventTests_f import *

class Test_toolMetadataError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ToolMetadataError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ToolMetadataError
    target = ToolTarget()
