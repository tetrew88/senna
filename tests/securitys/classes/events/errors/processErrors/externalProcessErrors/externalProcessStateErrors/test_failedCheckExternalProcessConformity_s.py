"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessStateErrors.failedCheckExternalProcessConformity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckExternalProcessConformity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckExternalProcessConformity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckExternalProcessConformity
    target = ExternalProcessTarget()
