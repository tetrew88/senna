"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileTagsErrors.failedRemoveBytesFileTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemoveBytesFileTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemoveBytesFileTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemoveBytesFileTag
    target = BytesFileTarget()
