"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAccessErrors.jsonFileInformationErrors.failedCheckJsonFileSymlink import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckJsonFileSymlink_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckJsonFileSymlink

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckJsonFileSymlink
    target = JsonFileTarget()
