"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostStateErrors.failedCheckExternalHostConformity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckExternalHostConformity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckExternalHostConformity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckExternalHostConformity
    target = ExternalHostTarget()
