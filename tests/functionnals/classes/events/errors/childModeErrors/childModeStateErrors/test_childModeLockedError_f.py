"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeStateErrors.childModeLockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_childModeLockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ChildModeLockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ChildModeLockedError
    target = ChildModeTarget()
