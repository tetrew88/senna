"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostLifeCycleErrors.failedUpdateSennaHost import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateSennaHost_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateSennaHost

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateSennaHost
    target = SennaHostTarget()
