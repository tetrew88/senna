"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessAccessErrors.failedCheckExternalProcessChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckExternalProcessChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckExternalProcessChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckExternalProcessChecksum
    target = ExternalProcessTarget()
