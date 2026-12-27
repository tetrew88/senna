"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolLifeCycleErrors.toolLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_toolLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ToolLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ToolLifeCycleError
    target = ToolTarget()
