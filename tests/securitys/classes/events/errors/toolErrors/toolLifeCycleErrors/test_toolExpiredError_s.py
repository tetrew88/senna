"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolLifeCycleErrors.toolExpiredError import *
from tests.commons.commonTargetEventTests_s import *

class Test_toolExpiredError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ToolExpiredError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ToolExpiredError
    target = ToolTarget()
