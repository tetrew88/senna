"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileAccessErrors.bytesFileInformationErrors.failedGetBytesFilePermissions import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetBytesFilePermissions_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetBytesFilePermissions

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetBytesFilePermissions
    target = BytesFileTarget()
