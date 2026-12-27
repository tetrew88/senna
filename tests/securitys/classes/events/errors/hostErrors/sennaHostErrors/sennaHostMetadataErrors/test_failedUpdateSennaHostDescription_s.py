"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostMetadataErrors.failedUpdateSennaHostDescription import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateSennaHostDescription_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateSennaHostDescription

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateSennaHostDescription
    target = SennaHostTarget()
