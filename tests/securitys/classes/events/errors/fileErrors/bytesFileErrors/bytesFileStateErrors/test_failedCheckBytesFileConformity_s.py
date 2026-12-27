"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileStateErrors.failedCheckBytesFileConformity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckBytesFileConformity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckBytesFileConformity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckBytesFileConformity
    target = BytesFileTarget()
