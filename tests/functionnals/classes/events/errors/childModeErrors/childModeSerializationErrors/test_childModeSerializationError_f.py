"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeSerializationErrors.childModeSerializationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_childModeSerializationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ChildModeSerializationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ChildModeSerializationError
    target = ChildModeTarget()
