"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileAccessErrors.bytesLogFileAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesLogFileAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesLogFileAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesLogFileAccessError
    target = BytesLogFileTarget()
