"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileAccessErrors.bytesLogFileAccessDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesLogFileAccessDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesLogFileAccessDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesLogFileAccessDenied
    target = BytesLogFileTarget()
