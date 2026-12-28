"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessAccessErrors.failedCheckSennaProcessChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckSennaProcessChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckSennaProcessChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckSennaProcessChecksum
    target = SennaProcessTarget()
