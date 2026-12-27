"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolStorageErrors.toolStorageError import *
from tests.commons.commonTargetEventTests_s import *

class Test_toolStorageError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ToolStorageError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ToolStorageError
    target = ToolTarget()
