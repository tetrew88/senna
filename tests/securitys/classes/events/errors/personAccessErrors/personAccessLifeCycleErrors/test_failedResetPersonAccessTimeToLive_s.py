"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessLifeCycleErrors.failedResetPersonAccessTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResetPersonAccessTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResetPersonAccessTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResetPersonAccessTimeToLive
    target = PersonAccessTarget()
