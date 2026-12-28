"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessLifeCycleErrors.failedUpdateSennaProcessTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateSennaProcessTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateSennaProcessTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateSennaProcessTimeToLive
    target = SennaProcessTarget()
