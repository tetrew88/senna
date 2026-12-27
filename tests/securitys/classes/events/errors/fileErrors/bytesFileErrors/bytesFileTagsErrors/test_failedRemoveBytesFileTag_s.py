"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileTagsErrors.failedRemoveBytesFileTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveBytesFileTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveBytesFileTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveBytesFileTag
    target = BytesFileTarget()
