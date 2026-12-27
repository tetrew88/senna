"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processMetadataErrors.failedUpdateProcessIdentity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateProcessIdentity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateProcessIdentity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateProcessIdentity
    target = ProcessTarget()
