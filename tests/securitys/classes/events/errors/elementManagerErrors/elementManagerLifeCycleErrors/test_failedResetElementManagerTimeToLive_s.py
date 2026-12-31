"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerLifeCycleErrors.failedResetElementManagerTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResetElementManagerTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResetElementManagerTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResetElementManagerTimeToLive
    target = ElementManagerTarget()