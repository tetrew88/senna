"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessLifeCycleErrors.failedResetSennaProcessTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResetSennaProcessTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResetSennaProcessTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResetSennaProcessTimeToLive
    target = SennaProcessTarget()
