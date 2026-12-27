"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentLifeCycleErrors.failedResetSystemComponentTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResetSystemComponentTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResetSystemComponentTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResetSystemComponentTimeToLive
    target = SystemComponentTarget()
