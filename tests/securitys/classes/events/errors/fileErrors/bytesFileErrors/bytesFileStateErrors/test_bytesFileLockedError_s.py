"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileStateErrors.bytesFileLockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesFileLockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesFileLockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesFileLockedError
    target = BytesFileTarget()
