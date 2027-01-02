"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeStateErrors.childModeUnlockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_childModeUnlockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ChildModeUnlockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ChildModeUnlockedError
    target = ChildModeTarget()
