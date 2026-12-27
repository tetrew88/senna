"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileError import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesFileError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesFileError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesFileError
    target = BytesFileTarget()
