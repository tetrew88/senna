"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostTagsErrors.failedAddSennaHostTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddSennaHostTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddSennaHostTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddSennaHostTag
    target = SennaHostTarget()
