"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileStateErrors.bytesFileUnlockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesFileUnlockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesFileUnlockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesFileUnlockedError
    target = BytesFileTarget()
