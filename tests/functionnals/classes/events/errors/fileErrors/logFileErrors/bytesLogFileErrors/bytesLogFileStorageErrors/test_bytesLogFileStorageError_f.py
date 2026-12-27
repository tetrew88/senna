"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileStorageErrors.bytesLogFileStorageError import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesLogFileStorageError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesLogFileStorageError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesLogFileStorageError
    target = BytesLogFileTarget()
