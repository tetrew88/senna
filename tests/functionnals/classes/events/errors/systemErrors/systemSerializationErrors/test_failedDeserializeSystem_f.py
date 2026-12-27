"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemSerializationErrors.failedDeserializeSystem import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeserializeSystem_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeserializeSystem

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeserializeSystem
    target = SystemTarget()
