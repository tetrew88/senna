"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileLifeCycleErrors.failedUpdateBytesLogFileTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateBytesLogFileTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateBytesLogFileTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateBytesLogFileTimeToLive
    target = BytesLogFileTarget()
