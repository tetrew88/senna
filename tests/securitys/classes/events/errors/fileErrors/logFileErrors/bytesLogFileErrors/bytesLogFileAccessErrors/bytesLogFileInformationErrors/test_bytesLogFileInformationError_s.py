"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileAccessErrors.bytesLogFileInformationErrors.bytesLogFileInformationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesLogFileInformationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesLogFileInformationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesLogFileInformationError
    target = BytesLogFileTarget()
