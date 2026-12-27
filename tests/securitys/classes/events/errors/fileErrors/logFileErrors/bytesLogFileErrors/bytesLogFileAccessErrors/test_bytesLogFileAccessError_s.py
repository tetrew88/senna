"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileAccessErrors.bytesLogFileAccessError import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesLogFileAccessError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesLogFileAccessError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesLogFileAccessError
    target = BytesLogFileTarget()
