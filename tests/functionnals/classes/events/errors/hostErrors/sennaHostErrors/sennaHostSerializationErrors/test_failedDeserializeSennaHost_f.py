"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostSerializationErrors.failedDeserializeSennaHost import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeserializeSennaHost_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeserializeSennaHost

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeserializeSennaHost
    target = SennaHostTarget()
