"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeStateErrors.childModeReadOnlyError import *
from tests.commons.commonTargetEventTests_s import *

class Test_childModeReadOnlyError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ChildModeReadOnlyError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ChildModeReadOnlyError
    target = ChildModeTarget()
