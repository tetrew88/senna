"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeStateErrors.childModeReadOnlyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_childModeReadOnlyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ChildModeReadOnlyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ChildModeReadOnlyError
    target = ChildModeTarget()
