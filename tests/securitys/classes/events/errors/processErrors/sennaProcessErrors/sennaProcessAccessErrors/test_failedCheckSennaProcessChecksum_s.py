"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessAccessErrors.failedCheckSennaProcessChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckSennaProcessChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckSennaProcessChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckSennaProcessChecksum
    target = SennaProcessTarget()
