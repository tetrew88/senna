"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileStateErrors.bytesLogFileInactiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesLogFileInactiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesLogFileInactiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesLogFileInactiveError
    target = BytesLogFileTarget()
