"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostMetadataErrors.failedUpdateExternalHostIdentity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateExternalHostIdentity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateExternalHostIdentity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateExternalHostIdentity
    target = ExternalHostTarget()
