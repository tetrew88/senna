"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileLifeCycleErrors.bytesLogFileLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesLogFileLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesLogFileLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesLogFileLifeCycleError
    target = BytesLogFileTarget()
