"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessMetadataErrors.failedUpdateSennaProcessIdentity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateSennaProcessIdentity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateSennaProcessIdentity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateSennaProcessIdentity
    target = SennaProcessTarget()
