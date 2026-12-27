"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileStateErrors.bytesLogFileInactiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesLogFileInactiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesLogFileInactiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesLogFileInactiveError
    target = BytesLogFileTarget()
