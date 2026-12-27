"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileError import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesLogFileError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesLogFileError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesLogFileError
    target = BytesLogFileTarget()
