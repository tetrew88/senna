"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostAccessErrors.failedCheckExternalHostChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckExternalHostChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckExternalHostChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckExternalHostChecksum
    target = ExternalHostTarget()
