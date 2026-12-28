"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modSerializationErrors.failedSerializeMod import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSerializeMod_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSerializeMod

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSerializeMod
    target = ModTarget()
