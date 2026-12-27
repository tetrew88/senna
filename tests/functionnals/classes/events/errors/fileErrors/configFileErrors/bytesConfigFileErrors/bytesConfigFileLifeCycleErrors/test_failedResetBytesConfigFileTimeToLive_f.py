"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileLifeCycleErrors.failedResetBytesConfigFileTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResetBytesConfigFileTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResetBytesConfigFileTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedResetBytesConfigFileTimeToLive
    target = BytesConfigFileTarget()
