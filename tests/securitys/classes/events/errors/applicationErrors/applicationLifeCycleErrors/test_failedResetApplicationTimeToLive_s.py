"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationLifeCycleErrors.failedResetApplicationTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResetApplicationTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResetApplicationTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResetApplicationTimeToLive
    target = ApplicationTarget()
