"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileError import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesFileError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesFileError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesFileError
    target = BytesFileTarget()
