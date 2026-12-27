"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileLifeCycleErrors.bytesLogFileExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesLogFileExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesLogFileExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesLogFileExpiredError
    target = BytesLogFileTarget()
