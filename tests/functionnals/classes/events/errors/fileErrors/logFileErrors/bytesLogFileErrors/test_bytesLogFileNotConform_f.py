"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesLogFileNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesLogFileNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesLogFileNotConform
    target = BytesLogFileTarget()
