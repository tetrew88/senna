"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileStateErrors.bytesLogFileLockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesLogFileLockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesLogFileLockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesLogFileLockedError
    target = BytesLogFileTarget()
