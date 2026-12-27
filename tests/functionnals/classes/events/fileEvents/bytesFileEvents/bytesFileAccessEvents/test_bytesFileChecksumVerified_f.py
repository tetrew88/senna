"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileAccessEvents.bytesFileChecksumVerified import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesFileChecksumVerified_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesFileChecksumVerified

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesFileChecksumVerified
    target = BytesFileTarget()
