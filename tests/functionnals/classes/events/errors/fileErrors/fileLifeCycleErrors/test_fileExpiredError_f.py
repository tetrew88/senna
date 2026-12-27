"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileLifeCycleErrors.fileExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_fileExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FileExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FileExpiredError
    target = FileTarget()
