"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processLifeCycleErrors.failedUpdateProcessTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateProcessTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateProcessTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateProcessTimeToLive
    target = ProcessTarget()
