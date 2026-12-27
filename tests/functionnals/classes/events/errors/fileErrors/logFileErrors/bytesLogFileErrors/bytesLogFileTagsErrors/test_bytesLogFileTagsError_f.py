"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileTagsErrors.bytesLogFileTagsError import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesLogFileTagsError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesLogFileTagsError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesLogFileTagsError
    target = BytesLogFileTarget()
