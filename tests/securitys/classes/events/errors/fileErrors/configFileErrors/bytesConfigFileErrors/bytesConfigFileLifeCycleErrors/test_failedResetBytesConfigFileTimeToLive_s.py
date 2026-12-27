"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileLifeCycleErrors.failedResetBytesConfigFileTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResetBytesConfigFileTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResetBytesConfigFileTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResetBytesConfigFileTimeToLive
    target = BytesConfigFileTarget()
