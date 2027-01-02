"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeAccessErrors.childModeAccessDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_childModeAccessDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ChildModeAccessDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ChildModeAccessDenied
    target = ChildModeTarget()
