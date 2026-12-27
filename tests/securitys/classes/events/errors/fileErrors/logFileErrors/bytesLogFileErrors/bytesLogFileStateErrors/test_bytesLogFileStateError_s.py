"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileStateErrors.bytesLogFileStateError import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesLogFileStateError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesLogFileStateError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesLogFileStateError
    target = BytesLogFileTarget()
