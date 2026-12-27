"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileStateErrors.bytesLogFileLockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesLogFileLockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesLogFileLockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesLogFileLockedError
    target = BytesLogFileTarget()
