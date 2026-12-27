"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostMetadataErrors.failedUpdateExternalHostIdentity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateExternalHostIdentity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateExternalHostIdentity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateExternalHostIdentity
    target = ExternalHostTarget()
