"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileMetadataErrors.failedUpdateJsonLogFileIdentity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateJsonLogFileIdentity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateJsonLogFileIdentity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateJsonLogFileIdentity
    target = JsonLogFileTarget()
