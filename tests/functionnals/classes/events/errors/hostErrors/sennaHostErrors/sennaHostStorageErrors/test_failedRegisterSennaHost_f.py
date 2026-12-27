"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostStorageErrors.failedRegisterSennaHost import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRegisterSennaHost_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRegisterSennaHost

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRegisterSennaHost
    target = SennaHostTarget()
