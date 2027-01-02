"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeStateErrors.childModeStateError import *
from tests.commons.commonTargetEventTests_f import *

class Test_childModeStateError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ChildModeStateError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ChildModeStateError
    target = ChildModeTarget()
