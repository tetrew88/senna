"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileTagsErrors.failedAddBytesFileTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAddBytesFileTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAddBytesFileTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAddBytesFileTag
    target = BytesFileTarget()
