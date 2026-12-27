"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileStateErrors.failedChangeJsonFilePriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeJsonFilePriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeJsonFilePriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeJsonFilePriority
    target = JsonFileTarget()
