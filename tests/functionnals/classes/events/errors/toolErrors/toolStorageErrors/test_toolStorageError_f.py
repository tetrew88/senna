"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolStorageErrors.toolStorageError import *
from tests.commons.commonTargetEventTests_f import *

class Test_toolStorageError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ToolStorageError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ToolStorageError
    target = ToolTarget()
