"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolTagsErrors.toolTagsError import *
from tests.commons.commonTargetEventTests_s import *

class Test_toolTagsError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ToolTagsError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ToolTagsError
    target = ToolTarget()
