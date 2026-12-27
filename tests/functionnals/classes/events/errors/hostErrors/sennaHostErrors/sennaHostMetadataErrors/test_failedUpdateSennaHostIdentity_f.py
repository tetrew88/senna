"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostMetadataErrors.failedUpdateSennaHostIdentity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateSennaHostIdentity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateSennaHostIdentity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateSennaHostIdentity
    target = SennaHostTarget()
