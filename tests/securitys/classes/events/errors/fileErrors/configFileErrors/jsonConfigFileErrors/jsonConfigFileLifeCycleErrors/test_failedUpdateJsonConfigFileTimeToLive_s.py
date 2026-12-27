"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileLifeCycleErrors.failedUpdateJsonConfigFileTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateJsonConfigFileTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateJsonConfigFileTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateJsonConfigFileTimeToLive
    target = JsonConfigFileTarget()
