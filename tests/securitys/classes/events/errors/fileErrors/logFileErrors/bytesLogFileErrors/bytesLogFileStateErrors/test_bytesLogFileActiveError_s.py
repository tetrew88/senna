"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileStateErrors.bytesLogFileActiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesLogFileActiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesLogFileActiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesLogFileActiveError
    target = BytesLogFileTarget()
