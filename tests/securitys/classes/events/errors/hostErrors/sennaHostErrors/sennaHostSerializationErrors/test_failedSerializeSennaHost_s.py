"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostSerializationErrors.failedSerializeSennaHost import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSerializeSennaHost_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSerializeSennaHost

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSerializeSennaHost
    target = SennaHostTarget()
