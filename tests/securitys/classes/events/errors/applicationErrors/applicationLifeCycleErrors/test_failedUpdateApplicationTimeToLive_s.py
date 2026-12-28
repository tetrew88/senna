"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationLifeCycleErrors.failedUpdateApplicationTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateApplicationTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateApplicationTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateApplicationTimeToLive
    target = ApplicationTarget()
