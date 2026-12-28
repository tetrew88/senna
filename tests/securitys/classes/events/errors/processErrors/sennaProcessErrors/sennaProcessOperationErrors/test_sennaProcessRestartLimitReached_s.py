"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessOperationErrors.sennaProcessRestartLimitReached import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaProcessRestartLimitReached_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaProcessRestartLimitReached

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaProcessRestartLimitReached
    target = SennaProcessTarget()
