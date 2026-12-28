"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessStateErrors.failedCheckSennaProcessConformity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckSennaProcessConformity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckSennaProcessConformity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckSennaProcessConformity
    target = SennaProcessTarget()
