"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileLifeCycleErrors.failedUpdateBytesConfigFileTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateBytesConfigFileTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateBytesConfigFileTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateBytesConfigFileTimeToLive
    target = BytesConfigFileTarget()
