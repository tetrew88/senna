"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modSerializationErrors.failedSerializeMod import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializeMod_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializeMod

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializeMod
    target = ModTarget()
