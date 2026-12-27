"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileOperationErrors.bytesLogFileAlreadyExists import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesLogFileAlreadyExists_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesLogFileAlreadyExists

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesLogFileAlreadyExists
    target = BytesLogFileTarget()
