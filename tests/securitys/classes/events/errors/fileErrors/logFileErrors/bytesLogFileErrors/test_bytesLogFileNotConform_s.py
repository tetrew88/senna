"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesLogFileNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesLogFileNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesLogFileNotConform
    target = BytesLogFileTarget()
