"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolStateErrors.toolReadOnlyError import *
from tests.commons.commonTargetEventTests_s import *

class Test_toolReadOnlyError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ToolReadOnlyError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ToolReadOnlyError
    target = ToolTarget()
