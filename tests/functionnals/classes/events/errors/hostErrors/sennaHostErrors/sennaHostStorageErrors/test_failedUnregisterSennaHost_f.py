"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostStorageErrors.failedUnregisterSennaHost import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnregisterSennaHost_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnregisterSennaHost

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnregisterSennaHost
    target = SennaHostTarget()
