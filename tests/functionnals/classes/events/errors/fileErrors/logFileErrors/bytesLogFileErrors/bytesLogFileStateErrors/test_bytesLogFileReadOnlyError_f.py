"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileStateErrors.bytesLogFileReadOnlyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesLogFileReadOnlyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesLogFileReadOnlyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesLogFileReadOnlyError
    target = BytesLogFileTarget()
