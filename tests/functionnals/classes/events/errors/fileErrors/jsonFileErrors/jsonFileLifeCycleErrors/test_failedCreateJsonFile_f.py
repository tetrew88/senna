"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileLifeCycleErrors.failedCreateJsonFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreateJsonFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreateJsonFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreateJsonFile
    target = JsonFileTarget()
