"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeAccessErrors.childModeAccessDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_childModeAccessDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ChildModeAccessDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ChildModeAccessDenied
    target = ChildModeTarget()
