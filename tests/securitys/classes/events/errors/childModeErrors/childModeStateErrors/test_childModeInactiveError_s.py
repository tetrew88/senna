"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeStateErrors.childModeInactiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_childModeInactiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ChildModeInactiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ChildModeInactiveError
    target = ChildModeTarget()
