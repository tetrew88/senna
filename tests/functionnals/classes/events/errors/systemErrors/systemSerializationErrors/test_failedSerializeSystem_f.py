"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemSerializationErrors.failedSerializeSystem import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializeSystem_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializeSystem

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializeSystem
    target = SystemTarget()
