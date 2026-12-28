"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modSerializationErrors.failedDeserializeMod import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeserializeMod_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeserializeMod

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeserializeMod
    target = ModTarget()
