"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileLifeCycleErrors.fileExpiredError import *
from tests.commons.commonTargetEventTests_s import *

class Test_fileExpiredError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FileExpiredError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FileExpiredError
    target = FileTarget()
