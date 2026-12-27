"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostSerializationErrors.failedDeserializeSennaHost import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeserializeSennaHost_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeserializeSennaHost

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeserializeSennaHost
    target = SennaHostTarget()
