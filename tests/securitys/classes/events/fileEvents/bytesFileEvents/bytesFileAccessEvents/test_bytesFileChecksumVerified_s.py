"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileAccessEvents.bytesFileChecksumVerified import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesFileChecksumVerified_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesFileChecksumVerified

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesFileChecksumVerified
    target = BytesFileTarget()
