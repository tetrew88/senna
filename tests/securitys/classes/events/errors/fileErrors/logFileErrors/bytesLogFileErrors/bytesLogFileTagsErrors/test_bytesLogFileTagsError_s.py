"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileTagsErrors.bytesLogFileTagsError import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesLogFileTagsError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesLogFileTagsError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesLogFileTagsError
    target = BytesLogFileTarget()
