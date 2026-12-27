"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileStateErrors.failedChangeJsonFilePriority import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeJsonFilePriority_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeJsonFilePriority

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeJsonFilePriority
    target = JsonFileTarget()
