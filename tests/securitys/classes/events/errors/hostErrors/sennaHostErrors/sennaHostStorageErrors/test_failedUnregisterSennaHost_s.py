"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostStorageErrors.failedUnregisterSennaHost import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnregisterSennaHost_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnregisterSennaHost

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnregisterSennaHost
    target = SennaHostTarget()
