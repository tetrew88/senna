"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeOperationErrors.childModeNotFound import *
from tests.commons.commonTargetEventTests_f import *

class Test_childModeNotFound_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ChildModeNotFound

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ChildModeNotFound
    target = ChildModeTarget()
