"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessMetadataErrors.failedUpdateExternalProcessIdentity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateExternalProcessIdentity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateExternalProcessIdentity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateExternalProcessIdentity
    target = ExternalProcessTarget()
