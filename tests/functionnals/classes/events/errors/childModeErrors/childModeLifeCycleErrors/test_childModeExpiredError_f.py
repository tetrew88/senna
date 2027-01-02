"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeLifeCycleErrors.childModeExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_childModeExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ChildModeExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ChildModeExpiredError
    target = ChildModeTarget()
