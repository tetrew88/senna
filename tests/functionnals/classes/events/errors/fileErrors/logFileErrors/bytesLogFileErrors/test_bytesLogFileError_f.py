"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileError import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesLogFileError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesLogFileError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesLogFileError
    target = BytesLogFileTarget()
