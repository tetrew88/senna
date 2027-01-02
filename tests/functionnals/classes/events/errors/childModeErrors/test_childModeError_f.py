"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeError import *
from tests.commons.commonTargetEventTests_f import *

class Test_childModeError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ChildModeError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ChildModeError
    target = ChildModeTarget()
