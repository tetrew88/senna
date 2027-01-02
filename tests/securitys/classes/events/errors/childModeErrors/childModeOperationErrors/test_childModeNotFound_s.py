"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeOperationErrors.childModeNotFound import *
from tests.commons.commonTargetEventTests_s import *

class Test_childModeNotFound_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ChildModeNotFound

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ChildModeNotFound
    target = ChildModeTarget()
