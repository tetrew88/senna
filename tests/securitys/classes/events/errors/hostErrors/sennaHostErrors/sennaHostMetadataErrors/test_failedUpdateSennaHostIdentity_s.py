"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostMetadataErrors.failedUpdateSennaHostIdentity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateSennaHostIdentity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateSennaHostIdentity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateSennaHostIdentity
    target = SennaHostTarget()
