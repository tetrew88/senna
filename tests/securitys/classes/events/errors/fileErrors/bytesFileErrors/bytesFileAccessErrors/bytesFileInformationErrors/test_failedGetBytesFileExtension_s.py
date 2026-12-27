"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileAccessErrors.bytesFileInformationErrors.failedGetBytesFileExtension import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetBytesFileExtension_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetBytesFileExtension

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetBytesFileExtension
    target = BytesFileTarget()
