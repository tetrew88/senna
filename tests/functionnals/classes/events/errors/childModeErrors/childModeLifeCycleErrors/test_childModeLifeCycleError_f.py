"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeLifeCycleErrors.childModeLifeCycleError import *
from tests.commons.commonTargetEventTests_f import *

class Test_childModeLifeCycleError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ChildModeLifeCycleError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ChildModeLifeCycleError
    target = ChildModeTarget()
