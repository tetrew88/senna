"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeStateErrors.childModeUnlockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_childModeUnlockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ChildModeUnlockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ChildModeUnlockedError
    target = ChildModeTarget()
