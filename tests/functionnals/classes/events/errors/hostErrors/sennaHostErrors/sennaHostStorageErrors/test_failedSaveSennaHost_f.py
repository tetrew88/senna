"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostStorageErrors.failedSaveSennaHost import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSaveSennaHost_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSaveSennaHost

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSaveSennaHost
    target = SennaHostTarget()
