"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileStateErrors.bytesLogFileUnlockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesLogFileUnlockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesLogFileUnlockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesLogFileUnlockedError
    target = BytesLogFileTarget()
