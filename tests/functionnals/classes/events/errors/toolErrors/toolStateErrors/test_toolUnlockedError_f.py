"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolStateErrors.toolUnlockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_toolUnlockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ToolUnlockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ToolUnlockedError
    target = ToolTarget()
