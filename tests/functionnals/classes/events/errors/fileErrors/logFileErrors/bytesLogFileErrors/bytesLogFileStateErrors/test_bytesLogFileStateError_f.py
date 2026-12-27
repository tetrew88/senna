"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileStateErrors.bytesLogFileStateError import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesLogFileStateError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesLogFileStateError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesLogFileStateError
    target = BytesLogFileTarget()
