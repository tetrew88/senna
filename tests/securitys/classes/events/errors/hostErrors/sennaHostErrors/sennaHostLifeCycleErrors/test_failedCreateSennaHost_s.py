"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostLifeCycleErrors.failedCreateSennaHost import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCreateSennaHost_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCreateSennaHost

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCreateSennaHost
    target = SennaHostTarget()
