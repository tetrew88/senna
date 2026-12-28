"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessAccessErrors.failedGetSennaProcessInformations import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetSennaProcessInformations_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetSennaProcessInformations

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetSennaProcessInformations
    target = SennaProcessTarget()
