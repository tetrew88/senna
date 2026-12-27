"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processLifeCycleErrors.failedUpdateProcessTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateProcessTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateProcessTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateProcessTimeToLive
    target = ProcessTarget()
