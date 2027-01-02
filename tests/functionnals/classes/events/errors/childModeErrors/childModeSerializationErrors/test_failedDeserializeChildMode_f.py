"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeSerializationErrors.failedDeserializeChildMode import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeserializeChildMode_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeserializeChildMode

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeserializeChildMode
    target = ChildModeTarget()
