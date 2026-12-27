"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileStateErrors.bytesFileLockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesFileLockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesFileLockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesFileLockedError
    target = BytesFileTarget()
