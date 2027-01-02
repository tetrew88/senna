"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeSerializationErrors.failedSerializeChildMode import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializeChildMode_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializeChildMode

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializeChildMode
    target = ChildModeTarget()
