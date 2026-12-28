"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessMetadataErrors.failedUpdateExternalProcessIdentity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateExternalProcessIdentity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateExternalProcessIdentity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateExternalProcessIdentity
    target = ExternalProcessTarget()
