"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostStorageErrors.failedLoadSennaHost import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLoadSennaHost_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLoadSennaHost

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLoadSennaHost
    target = SennaHostTarget()
