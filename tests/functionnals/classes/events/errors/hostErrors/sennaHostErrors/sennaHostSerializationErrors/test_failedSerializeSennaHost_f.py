"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostSerializationErrors.failedSerializeSennaHost import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializeSennaHost_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializeSennaHost

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializeSennaHost
    target = SennaHostTarget()
