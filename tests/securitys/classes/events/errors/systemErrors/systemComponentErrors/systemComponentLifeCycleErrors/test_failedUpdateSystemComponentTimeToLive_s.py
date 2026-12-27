"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentLifeCycleErrors.failedUpdateSystemComponentTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateSystemComponentTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateSystemComponentTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateSystemComponentTimeToLive
    target = SystemComponentTarget()
