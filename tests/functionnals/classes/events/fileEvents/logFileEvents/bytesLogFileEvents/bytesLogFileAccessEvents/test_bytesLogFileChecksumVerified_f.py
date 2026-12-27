"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileAccessEvents.bytesLogFileChecksumVerified import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesLogFileChecksumVerified_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesLogFileChecksumVerified

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesLogFileChecksumVerified
    target = BytesLogFileTarget()
