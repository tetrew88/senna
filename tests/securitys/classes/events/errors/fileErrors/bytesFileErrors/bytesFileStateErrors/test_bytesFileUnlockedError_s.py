"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileStateErrors.bytesFileUnlockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesFileUnlockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesFileUnlockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesFileUnlockedError
    target = BytesFileTarget()
