"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeStateErrors.childModePriorityError import *
from tests.commons.commonTargetEventTests_f import *

class Test_childModePriorityError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ChildModePriorityError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ChildModePriorityError
    target = ChildModeTarget()
