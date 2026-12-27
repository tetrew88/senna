"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileAccessEvents.bytesLogFileChecksumComputed import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesLogFileChecksumComputed_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesLogFileChecksumComputed

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesLogFileChecksumComputed
    target = BytesLogFileTarget()
