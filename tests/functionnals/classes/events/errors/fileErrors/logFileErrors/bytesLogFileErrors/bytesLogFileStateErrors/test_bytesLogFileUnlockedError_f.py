"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileStateErrors.bytesLogFileUnlockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesLogFileUnlockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesLogFileUnlockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesLogFileUnlockedError
    target = BytesLogFileTarget()
