"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeLifeCycleErrors.childModeLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_childModeLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ChildModeLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ChildModeLifeCycleError
    target = ChildModeTarget()
