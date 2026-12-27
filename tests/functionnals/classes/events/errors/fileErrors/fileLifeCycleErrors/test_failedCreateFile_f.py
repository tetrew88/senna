"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileLifeCycleErrors.failedCreateFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreateFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreateFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreateFile
    target = FileTarget()
