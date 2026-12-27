"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileOperationErrors.bytesFileNotFound import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesFileNotFound_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesFileNotFound

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesFileNotFound
    target = BytesFileTarget()
