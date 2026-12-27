"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileAccessEvents.bytesLogFileChecksumVerified import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesLogFileChecksumVerified_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesLogFileChecksumVerified

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesLogFileChecksumVerified
    target = BytesLogFileTarget()
