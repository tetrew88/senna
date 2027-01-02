"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeStateErrors.childModeLockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_childModeLockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ChildModeLockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ChildModeLockedError
    target = ChildModeTarget()
