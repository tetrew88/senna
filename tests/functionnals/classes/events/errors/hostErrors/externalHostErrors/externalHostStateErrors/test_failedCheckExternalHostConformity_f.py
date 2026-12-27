"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostStateErrors.failedCheckExternalHostConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckExternalHostConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckExternalHostConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckExternalHostConformity
    target = ExternalHostTarget()
