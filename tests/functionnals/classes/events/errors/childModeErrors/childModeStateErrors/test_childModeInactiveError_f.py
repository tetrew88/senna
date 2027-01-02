"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeStateErrors.childModeInactiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_childModeInactiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ChildModeInactiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ChildModeInactiveError
    target = ChildModeTarget()
