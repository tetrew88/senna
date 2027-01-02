"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeAccessErrors.childModeAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_childModeAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ChildModeAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ChildModeAccessError
    target = ChildModeTarget()
