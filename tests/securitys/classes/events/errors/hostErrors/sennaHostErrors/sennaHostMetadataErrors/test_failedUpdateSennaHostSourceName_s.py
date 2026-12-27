"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostMetadataErrors.failedUpdateSennaHostSourceName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateSennaHostSourceName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateSennaHostSourceName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateSennaHostSourceName
    target = SennaHostTarget()
