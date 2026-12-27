"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostTagsErrors.failedUpdateSennaHostTags import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateSennaHostTags_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateSennaHostTags

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateSennaHostTags
    target = SennaHostTarget()
