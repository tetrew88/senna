"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileStateErrors.bytesLogFileActiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesLogFileActiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesLogFileActiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesLogFileActiveError
    target = BytesLogFileTarget()
