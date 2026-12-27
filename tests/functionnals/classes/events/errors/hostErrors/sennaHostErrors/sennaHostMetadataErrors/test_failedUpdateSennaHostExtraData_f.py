"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostMetadataErrors.failedUpdateSennaHostExtraData import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateSennaHostExtraData_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateSennaHostExtraData

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateSennaHostExtraData
    target = SennaHostTarget()
