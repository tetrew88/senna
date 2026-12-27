"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileStateErrors.failedCheckBytesLogFileConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckBytesLogFileConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckBytesLogFileConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckBytesLogFileConformity
    target = BytesLogFileTarget()
