"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileLifeCycleErrors.failedResetJsonConfigFileTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResetJsonConfigFileTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResetJsonConfigFileTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResetJsonConfigFileTimeToLive
    target = JsonConfigFileTarget()
