"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personLifeCycleErrors.failedUpdatePersonTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdatePersonTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdatePersonTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdatePersonTimeToLive
    target = PersonTarget()
