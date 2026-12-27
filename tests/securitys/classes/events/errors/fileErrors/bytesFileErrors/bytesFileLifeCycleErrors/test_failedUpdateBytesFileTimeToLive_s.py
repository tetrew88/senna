"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileLifeCycleErrors.failedUpdateBytesFileTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateBytesFileTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateBytesFileTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateBytesFileTimeToLive
    target = BytesFileTarget()
