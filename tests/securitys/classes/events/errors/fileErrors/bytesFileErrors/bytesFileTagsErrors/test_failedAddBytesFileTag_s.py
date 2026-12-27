"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileTagsErrors.failedAddBytesFileTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddBytesFileTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddBytesFileTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddBytesFileTag
    target = BytesFileTarget()
