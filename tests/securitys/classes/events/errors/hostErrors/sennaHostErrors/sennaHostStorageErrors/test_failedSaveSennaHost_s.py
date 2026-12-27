"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostStorageErrors.failedSaveSennaHost import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSaveSennaHost_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSaveSennaHost

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSaveSennaHost
    target = SennaHostTarget()
