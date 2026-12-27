"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostStorageErrors.failedLoadSennaHost import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLoadSennaHost_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLoadSennaHost

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLoadSennaHost
    target = SennaHostTarget()
