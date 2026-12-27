"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileOperationErrors.bytesLogFileNotFound import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesLogFileNotFound_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesLogFileNotFound

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesLogFileNotFound
    target = BytesLogFileTarget()
