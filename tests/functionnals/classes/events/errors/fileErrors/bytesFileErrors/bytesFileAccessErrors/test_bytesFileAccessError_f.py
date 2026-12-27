"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileAccessErrors.bytesFileAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesFileAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesFileAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesFileAccessError
    target = BytesFileTarget()
