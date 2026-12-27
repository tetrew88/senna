"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostStateErrors.failedCheckSennaHostConformity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckSennaHostConformity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckSennaHostConformity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckSennaHostConformity
    target = SennaHostTarget()
