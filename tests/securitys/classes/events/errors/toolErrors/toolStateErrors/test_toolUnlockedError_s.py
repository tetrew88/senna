"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolStateErrors.toolUnlockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_toolUnlockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ToolUnlockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ToolUnlockedError
    target = ToolTarget()
