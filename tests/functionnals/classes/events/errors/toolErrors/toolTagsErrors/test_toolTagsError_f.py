"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolTagsErrors.toolTagsError import *
from tests.commons.commonTargetEventTests_f import *

class Test_toolTagsError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ToolTagsError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ToolTagsError
    target = ToolTarget()
