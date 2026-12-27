"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostTagsErrors.failedRemoveSennaHostTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemoveSennaHostTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemoveSennaHostTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemoveSennaHostTag
    target = SennaHostTarget()
