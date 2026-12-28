"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessAccessErrors.failedGetSennaProcessInformations import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedGetSennaProcessInformations_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedGetSennaProcessInformations

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedGetSennaProcessInformations
    target = SennaProcessTarget()
