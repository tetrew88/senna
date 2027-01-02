"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeAccessErrors.childModeAccessError import *
from tests.commons.commonTargetEventTests_s import *

class Test_childModeAccessError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ChildModeAccessError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ChildModeAccessError
    target = ChildModeTarget()
