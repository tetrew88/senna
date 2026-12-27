"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolLifeCycleErrors.toolLifeCycleError import *
from tests.commons.commonTargetEventTests_f import *

class Test_toolLifeCycleError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ToolLifeCycleError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ToolLifeCycleError
    target = ToolTarget()
