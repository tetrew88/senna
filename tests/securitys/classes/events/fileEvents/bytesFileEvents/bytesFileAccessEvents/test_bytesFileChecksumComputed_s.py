"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileAccessEvents.bytesFileChecksumComputed import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesFileChecksumComputed_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesFileChecksumComputed

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesFileChecksumComputed
    target = BytesFileTarget()
