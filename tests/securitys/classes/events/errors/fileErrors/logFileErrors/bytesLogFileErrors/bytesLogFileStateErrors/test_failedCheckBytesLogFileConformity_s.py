"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileStateErrors.failedCheckBytesLogFileConformity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckBytesLogFileConformity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckBytesLogFileConformity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckBytesLogFileConformity
    target = BytesLogFileTarget()
