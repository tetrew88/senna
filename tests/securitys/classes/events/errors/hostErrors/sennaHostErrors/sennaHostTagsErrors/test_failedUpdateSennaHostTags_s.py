"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostTagsErrors.failedUpdateSennaHostTags import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateSennaHostTags_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateSennaHostTags

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateSennaHostTags
    target = SennaHostTarget()
