"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeError import *
from tests.commons.commonTargetEventTests_s import *

class Test_childModeError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ChildModeError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ChildModeError
    target = ChildModeTarget()
