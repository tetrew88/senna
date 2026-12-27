"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostMetadataErrors.failedUpdateSennaHostDescription import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateSennaHostDescription_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateSennaHostDescription

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateSennaHostDescription
    target = SennaHostTarget()
