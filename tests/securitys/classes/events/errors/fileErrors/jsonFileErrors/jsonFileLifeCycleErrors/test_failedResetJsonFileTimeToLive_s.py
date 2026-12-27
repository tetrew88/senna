"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileLifeCycleErrors.failedResetJsonFileTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResetJsonFileTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResetJsonFileTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResetJsonFileTimeToLive
    target = JsonFileTarget()
