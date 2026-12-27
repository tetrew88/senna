"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileAccessErrors.bytesLogFileAccessDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesLogFileAccessDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesLogFileAccessDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesLogFileAccessDenied
    target = BytesLogFileTarget()
