"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileAccessErrors.failedInspectFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInspectFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInspectFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInspectFile
    target = FileTarget()
