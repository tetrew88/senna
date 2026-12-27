"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileStorageErrors.bytesFileStorageError import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesFileStorageError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesFileStorageError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesFileStorageError
    target = BytesFileTarget()
