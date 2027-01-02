"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeStateErrors.childModeStateError import *
from tests.commons.commonTargetEventTests_s import *

class Test_childModeStateError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ChildModeStateError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ChildModeStateError
    target = ChildModeTarget()
