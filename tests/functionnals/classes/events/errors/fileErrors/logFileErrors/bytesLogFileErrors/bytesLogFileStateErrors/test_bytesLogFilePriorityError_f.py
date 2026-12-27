"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileStateErrors.bytesLogFilePriorityError import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesLogFilePriorityError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesLogFilePriorityError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesLogFilePriorityError
    target = BytesLogFileTarget()
