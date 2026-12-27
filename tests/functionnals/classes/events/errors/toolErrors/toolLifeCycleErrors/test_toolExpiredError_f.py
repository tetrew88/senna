"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolLifeCycleErrors.toolExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_toolExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ToolExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ToolExpiredError
    target = ToolTarget()
