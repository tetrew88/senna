"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeStateErrors.childModeActiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_childModeActiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ChildModeActiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ChildModeActiveError
    target = ChildModeTarget()
