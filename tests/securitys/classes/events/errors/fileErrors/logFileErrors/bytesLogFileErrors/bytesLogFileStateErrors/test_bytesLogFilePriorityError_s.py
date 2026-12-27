"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileStateErrors.bytesLogFilePriorityError import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesLogFilePriorityError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesLogFilePriorityError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesLogFilePriorityError
    target = BytesLogFileTarget()
