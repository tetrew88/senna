"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeOperationErrors.childModeOperationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_childModeOperationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ChildModeOperationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ChildModeOperationError
    target = ChildModeTarget()
