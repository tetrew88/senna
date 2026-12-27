"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostTagsErrors.failedAddSennaHostTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAddSennaHostTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAddSennaHostTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAddSennaHostTag
    target = SennaHostTarget()
