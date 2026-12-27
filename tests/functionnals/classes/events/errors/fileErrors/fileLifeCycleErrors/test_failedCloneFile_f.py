"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileLifeCycleErrors.failedCloneFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCloneFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCloneFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCloneFile
    target = FileTarget()
