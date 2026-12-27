"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileMetadataErrors.failedUpdateJsonLogFileIdentity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateJsonLogFileIdentity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateJsonLogFileIdentity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateJsonLogFileIdentity
    target = JsonLogFileTarget()
