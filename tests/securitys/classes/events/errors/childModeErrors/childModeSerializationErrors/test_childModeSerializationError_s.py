"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeSerializationErrors.childModeSerializationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_childModeSerializationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ChildModeSerializationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ChildModeSerializationError
    target = ChildModeTarget()
