"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileLifeCycleErrors.failedUpdateBytesConfigFileTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateBytesConfigFileTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateBytesConfigFileTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateBytesConfigFileTimeToLive
    target = BytesConfigFileTarget()
