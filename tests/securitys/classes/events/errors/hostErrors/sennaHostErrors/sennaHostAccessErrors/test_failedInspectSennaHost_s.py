"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostAccessErrors.failedInspectSennaHost import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInspectSennaHost_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInspectSennaHost

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInspectSennaHost
    target = SennaHostTarget()
