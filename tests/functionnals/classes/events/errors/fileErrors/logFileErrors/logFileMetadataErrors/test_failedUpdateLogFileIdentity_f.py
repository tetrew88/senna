"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileMetadataErrors.failedUpdateLogFileIdentity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateLogFileIdentity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateLogFileIdentity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateLogFileIdentity
    target = LogFileTarget()
