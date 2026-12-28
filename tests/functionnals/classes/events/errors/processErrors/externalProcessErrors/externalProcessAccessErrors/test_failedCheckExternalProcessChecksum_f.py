"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessAccessErrors.failedCheckExternalProcessChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckExternalProcessChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckExternalProcessChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckExternalProcessChecksum
    target = ExternalProcessTarget()
