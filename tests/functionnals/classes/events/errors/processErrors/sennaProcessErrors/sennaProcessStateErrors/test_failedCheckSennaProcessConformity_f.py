"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessStateErrors.failedCheckSennaProcessConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckSennaProcessConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckSennaProcessConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckSennaProcessConformity
    target = SennaProcessTarget()
