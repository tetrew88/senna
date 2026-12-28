"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modSerializationErrors.failedDeserializeMod import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeserializeMod_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeserializeMod

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeserializeMod
    target = ModTarget()
