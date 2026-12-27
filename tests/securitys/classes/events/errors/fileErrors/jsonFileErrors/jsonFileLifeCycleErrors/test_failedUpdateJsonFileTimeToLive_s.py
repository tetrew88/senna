"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileLifeCycleErrors.failedUpdateJsonFileTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateJsonFileTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateJsonFileTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateJsonFileTimeToLive
    target = JsonFileTarget()
