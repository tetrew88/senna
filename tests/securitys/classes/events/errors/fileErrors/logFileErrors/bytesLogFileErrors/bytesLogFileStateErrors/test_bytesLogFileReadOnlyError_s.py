"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileStateErrors.bytesLogFileReadOnlyError import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesLogFileReadOnlyError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesLogFileReadOnlyError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesLogFileReadOnlyError
    target = BytesLogFileTarget()
