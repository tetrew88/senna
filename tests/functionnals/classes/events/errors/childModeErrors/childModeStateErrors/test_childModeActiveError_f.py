"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeStateErrors.childModeActiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_childModeActiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ChildModeActiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ChildModeActiveError
    target = ChildModeTarget()
