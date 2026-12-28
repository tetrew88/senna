"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessLifeCycleErrors.failedUpdateSennaProcessTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateSennaProcessTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateSennaProcessTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateSennaProcessTimeToLive
    target = SennaProcessTarget()
