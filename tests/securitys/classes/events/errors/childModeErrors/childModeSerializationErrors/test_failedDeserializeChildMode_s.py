"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeSerializationErrors.failedDeserializeChildMode import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeserializeChildMode_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeserializeChildMode

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeserializeChildMode
    target = ChildModeTarget()
