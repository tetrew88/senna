"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileStateErrors.failedCheckBytesFileConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckBytesFileConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckBytesFileConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckBytesFileConformity
    target = BytesFileTarget()
