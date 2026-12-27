"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostMetadataErrors.failedUpdateSennaHostExtraData import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateSennaHostExtraData_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateSennaHostExtraData

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateSennaHostExtraData
    target = SennaHostTarget()
