"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessLifeCycleErrors.failedUpdatePersonAccessTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdatePersonAccessTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdatePersonAccessTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdatePersonAccessTimeToLive
    target = PersonAccessTarget()
