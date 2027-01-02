"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeOperationErrors.childModeOperationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_childModeOperationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ChildModeOperationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ChildModeOperationError
    target = ChildModeTarget()
