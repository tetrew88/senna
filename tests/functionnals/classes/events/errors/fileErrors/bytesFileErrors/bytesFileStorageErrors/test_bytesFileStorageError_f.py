"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileStorageErrors.bytesFileStorageError import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesFileStorageError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesFileStorageError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesFileStorageError
    target = BytesFileTarget()
