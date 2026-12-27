"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostTagsErrors.failedRemoveSennaHostTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveSennaHostTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveSennaHostTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveSennaHostTag
    target = SennaHostTarget()
