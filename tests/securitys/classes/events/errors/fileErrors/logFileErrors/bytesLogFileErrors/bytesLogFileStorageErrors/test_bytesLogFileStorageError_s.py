"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileStorageErrors.bytesLogFileStorageError import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesLogFileStorageError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesLogFileStorageError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesLogFileStorageError
    target = BytesLogFileTarget()
