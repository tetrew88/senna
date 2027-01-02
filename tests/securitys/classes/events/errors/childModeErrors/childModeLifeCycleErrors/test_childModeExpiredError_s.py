"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeLifeCycleErrors.childModeExpiredError import *
from tests.commons.commonTargetEventTests_s import *

class Test_childModeExpiredError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ChildModeExpiredError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ChildModeExpiredError
    target = ChildModeTarget()
