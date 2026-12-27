"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostMetadataErrors.failedUpdateSennaHostSourceName import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateSennaHostSourceName_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateSennaHostSourceName

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateSennaHostSourceName
    target = SennaHostTarget()
