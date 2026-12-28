"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessLifeCycleErrors.failedResetSennaProcessTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResetSennaProcessTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResetSennaProcessTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedResetSennaProcessTimeToLive
    target = SennaProcessTarget()
