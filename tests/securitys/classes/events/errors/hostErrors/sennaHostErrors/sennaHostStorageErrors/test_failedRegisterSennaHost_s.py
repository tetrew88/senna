"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostStorageErrors.failedRegisterSennaHost import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRegisterSennaHost_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRegisterSennaHost

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRegisterSennaHost
    target = SennaHostTarget()
