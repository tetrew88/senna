"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personLifeCycleErrors.failedResetPersonTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResetPersonTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResetPersonTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResetPersonTimeToLive
    target = PersonTarget()
