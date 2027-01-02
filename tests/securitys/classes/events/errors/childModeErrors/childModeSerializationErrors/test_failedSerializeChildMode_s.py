"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeSerializationErrors.failedSerializeChildMode import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSerializeChildMode_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSerializeChildMode

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSerializeChildMode
    target = ChildModeTarget()
